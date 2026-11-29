"""轻量压测脚本：用于连接池参数 A/B 对照。

为什么不用 JMeter 做这次对照：
    压测端与服务端同机部署时，JMeter（JVM + 50 线程）自身开销会成为瓶颈。
    实测同一后端、同一脚本：JMeter 50 并发 755ms/49 TPS，本脚本 56ms/802 TPS，
    相差 16 倍，说明 JMeter 侧数据已不可用于判断服务端性能。

用法：
    python bench.py --threads 10 50 100 --loops 30 --label pool50

输出：控制台表格 + results/<label>.json
"""
import argparse
import http.client
import json
import os
import statistics
import threading
import time
import urllib.request

HOST, PORT = "localhost", 9090
BASE = f"http://{HOST}:{PORT}"
PAGE = "/book/page?pageNum=1&pageSize=10"
TOKEN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "token.txt")


def login():
    req = urllib.request.Request(
        BASE + "/user/login",
        data=json.dumps({"username": "admin", "password": "admin"}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())["data"]["token"]


def hit(url, token):
    t0 = time.perf_counter()
    req = urllib.request.Request(url, headers={"token": token})
    with urllib.request.urlopen(req, timeout=60) as r:
        r.read()
    return (time.perf_counter() - t0) * 1000


def one_round(token, threads, loops, keepalive=False):
    lat = []
    lock = threading.Lock()

    def worker():
        local = []
        if keepalive:
            # 每条线程复用一条 HTTP 长连接，避免把 TCP 建连开销算进请求耗时
            conn = http.client.HTTPConnection(HOST, PORT, timeout=60)
            hdr = {"token": token}
            for _ in range(loops):
                t0 = time.perf_counter()
                try:
                    conn.request("GET", PAGE, headers=hdr)
                    conn.getresponse().read()
                    local.append((time.perf_counter() - t0) * 1000)
                except Exception:
                    local.append(-1.0)
                    conn.close()
                    conn = http.client.HTTPConnection(HOST, PORT, timeout=60)
            conn.close()
        else:
            for _ in range(loops):
                try:
                    local.append(hit(BASE + PAGE, token))
                except Exception:
                    local.append(-1.0)
        with lock:
            lat.extend(local)

    t0 = time.perf_counter()
    ts = [threading.Thread(target=worker) for _ in range(threads)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    wall = time.perf_counter() - t0

    ok = sorted(x for x in lat if x > 0)
    p = lambda q: ok[min(len(ok) - 1, int(len(ok) * q))]
    return {
        "threads": threads,
        "loops": loops,
        "requests": len(lat),
        "failed": len(lat) - len(ok),
        "wall_s": round(wall, 2),
        "tps": round(len(lat) / wall, 1),
        "avg_ms": round(statistics.mean(ok), 1),
        "median_ms": round(statistics.median(ok), 1),
        "p90_ms": round(p(0.90), 1),
        "p95_ms": round(p(0.95), 1),
        "max_ms": round(max(ok), 1),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, nargs="+", default=[10, 50, 100])
    ap.add_argument("--loops", type=int, default=30)
    ap.add_argument("--label", default="bench")
    ap.add_argument("--token", default=None)
    ap.add_argument("--keepalive", action="store_true",
                    help="每条线程复用长连接（浏览器真实行为），排除 TCP 建连开销")
    args = ap.parse_args()

    token = args.token or (open(TOKEN_FILE).read().strip() if os.path.exists(TOKEN_FILE) else login())

    # 预热：避免首轮把 JIT 编译和连接建立算进结果
    for _ in range(20):
        hit(BASE + PAGE, token)
    time.sleep(1)

    rows = []
    print(f"\n{'并发':>4} {'请求数':>6} {'失败':>4} {'均值ms':>7} {'中位ms':>7} "
          f"{'P90':>6} {'P95':>6} {'最大':>7} {'TPS':>7}")
    for n in args.threads:
        r = one_round(token, n, args.loops, keepalive=args.keepalive)
        rows.append(r)
        print(f"{r['threads']:>4} {r['requests']:>6} {r['failed']:>4} "
              f"{r['avg_ms']:>7} {r['median_ms']:>7} {r['p90_ms']:>6} "
              f"{r['p95_ms']:>6} {r['max_ms']:>7} {r['tps']:>7}")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", f"{args.label}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"label": args.label, "loops": args.loops, "client": "python-http.client" if args.keepalive else "python-urllib",
                   "keepalive": args.keepalive,
                   "rows": rows}, f, ensure_ascii=False, indent=2)
    print(f"\n已保存 {out}")


if __name__ == "__main__":
    main()
