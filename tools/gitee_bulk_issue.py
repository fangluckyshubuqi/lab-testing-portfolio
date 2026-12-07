# -*- coding: utf-8 -*-
"""按 docs/缺陷录入清单.md 批量创建 Gitee Issue（仅标准库，无需安装依赖）。

用法（PowerShell，在 SoftwareTesting-Portfolio 目录下）：

    $env:GITEE_TOKEN="你的私人令牌"
    python tools/gitee_bulk_issue.py

可选参数：

    --dry-run              只解析清单并打印，不调用接口
    --only BUG-002,BUG-003 只提交指定编号

特性：
    1. 自动创建清单里声明的 8 个标签（已存在的跳过，不报错）
    2. 以标题去重，重复执行不会产生重复 Issue
    3. 单条失败不中断，最后统一汇总
    4. 结果写入 docs/Issue编号对照.md
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

OWNER = "fang-zihan-luckey"
REPO = "lab-testing-portfolio"
API = "https://gitee.com/api/v5"
MANIFEST = os.path.join("docs", "缺陷录入清单.md")
REPORT = os.path.join("docs", "Issue编号对照.md")

LABELS = {
    "P1": "E64545",
    "P2": "E6A23C",
    "P3": "4A90D9",
    "功能缺陷": "909399",
    "安全缺陷": "8E44AD",
    "数据缺陷": "B87333",
    "易用性缺陷": "67C23A",
    "配置缺陷": "606266",
}


def call(method, path, token, **params):
    """发一个 API 请求，返回 (状态码, 解析后的 JSON 或原始文本)。"""
    params["access_token"] = token
    data = None
    if method == "GET":
        url = "%s%s?%s" % (API, path, urllib.parse.urlencode(params))
    else:
        url = "%s%s" % (API, path)
        # 表单值里的 / 保留原样，Gitee 的 repo 参数（owner/repo）被编码成 %2F 会认不出来
        data = "&".join(
            "%s=%s" % (k, urllib.parse.quote(str(v), safe="/"))
            for k, v in params.items()
        ).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    req.add_header("User-Agent", "lab-testing-portfolio-issue-bot")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw.strip() else None
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "ignore")
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, raw


def call_json(method, path, payload):
    """以 JSON 请求体发请求（Gitee 写接口要求 application/json）。"""
    url = "%s%s" % (API, path)
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json;charset=UTF-8")
    req.add_header("User-Agent", "lab-testing-portfolio-issue-bot")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw.strip() else None
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "ignore")
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, raw


def parse_manifest(path):
    """从清单里解析出 [(编号, 标题, 正文, [标签...]), ...]。"""
    with open(path, encoding="utf-8") as f:
        text = f.read()

    block_re = re.compile(
        r"^### \d+\. (BUG-\d+)\s*$(.*?)(?=^### \d+\. BUG-|^## |\Z)",
        re.S | re.M,
    )
    title_re = re.compile(r"\*\*① 标题\*\*.*?\n\s*(`{3,})[^\n]*\n(.*?)\n\1", re.S)
    body_re = re.compile(r"\*\*② 正文\*\*.*?\n\s*(`{3,})markdown[^\n]*\n(.*?)\n\1", re.S)
    label_re = re.compile(r"\*\*③ 标签\*\*[：:]\s*(.+)")

    items = []
    for m in block_re.finditer(text):
        bug_id, chunk = m.group(1), m.group(2)
        t = title_re.search(chunk)
        b = body_re.search(chunk)
        l = label_re.search(chunk)
        if not (t and b and l):
            print("  [跳过] %s 解析失败（标题/正文/标签缺失）" % bug_id)
            continue
        labels = re.findall(r"`([^`]+)`", l.group(1))
        items.append((bug_id, t.group(2).strip(), b.group(2).strip(), labels))
    return items


def ensure_labels(token, dry_run):
    """补齐缺失的标签。"""
    status, resp = call("GET", "/repos/%s/%s/labels" % (OWNER, REPO), token, per_page=100)
    if status != 200:
        print("读取标签失败：%s %s" % (status, resp))
        return False
    existing = {x["name"] for x in (resp or [])}
    for name, color in LABELS.items():
        if name in existing:
            print("  标签已存在：%s" % name)
            continue
        if dry_run:
            print("  [dry-run] 将创建标签：%s" % name)
            continue
        s, r = call(
            "POST",
            "/repos/%s/%s/labels" % (OWNER, REPO),
            token,
            name=name,
            color=color,
        )
        if s in (201, 200):
            print("  已创建标签：%s" % name)
        elif s == 400 and "already exists" in str(r):
            print("  标签已存在：%s" % name)
        else:
            print("  创建标签失败：%s -> %s %s" % (name, s, r))
    return True


def existing_titles(token):
    """拉取仓库里已存在的 Issue 标题，用于去重。"""
    titles = set()
    page = 1
    while True:
        status, resp = call(
            "GET",
            "/repos/%s/%s/issues" % (OWNER, REPO),
            token,
            state="all",
            per_page=100,
            page=page,
        )
        if status != 200 or not resp:
            break
        for it in resp:
            titles.add(it.get("title", "").strip())
        if len(resp) < 100:
            break
        page += 1
    return titles


def fetch_issues(token):
    """拉取仓库全部 Issue（含已关闭），返回 [{number,title,html_url}, ...]。"""
    out = []
    page = 1
    while True:
        status, resp = call(
            "GET",
            "/repos/%s/%s/issues" % (OWNER, REPO),
            token,
            state="all",
            per_page=100,
            page=page,
        )
        if status != 200 or not resp:
            break
        out.extend(resp)
        if len(resp) < 100:
            break
        page += 1
    return out


def write_report(token, items):
    """按清单顺序生成编号对照表，未创建的标为「待建」。"""
    issues = fetch_issues(token)
    by_title = {x.get("title", "").strip(): x for x in issues}
    lines = [
        "# Issue 编号对照",
        "",
        "> 缺陷清单与仓库 Issue 的对应关系，按优先级排列。",
        "> Gitee 每个账号每天限发 5 条 Issue，未建完的条目次日继续补录，已建的会自动跳过。",
        "",
        "| 缺陷编号 | Issue | 标题 |",
        "|---|---|---|",
    ]
    for bug_id, title, body, labels in items:
        hit = by_title.get(title.strip())
        num = hit.get("number") if hit else "待建"
        lines.append("| %s | %s | %s |" % (bug_id, num, title))
    lines.append("")
    lines.append("## 链接")
    lines.append("")
    for bug_id, title, body, labels in items:
        hit = by_title.get(title.strip())
        if hit:
            lines.append("- %s %s %s" % (bug_id, hit.get("number"), hit.get("html_url", "")))
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("编号已写入 %s" % REPORT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="只解析不提交")
    ap.add_argument("--only", default="", help="只提交指定编号，逗号分隔")
    ap.add_argument("--token", default="", help="私人令牌，也可用环境变量 GITEE_TOKEN")
    args = ap.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    token = (args.token or os.environ.get("GITEE_TOKEN", "")).strip()
    if not token and not args.dry_run:
        print("没有拿到令牌。两种写法二选一：")
        print('  1) python tools/gitee_bulk_issue.py --token 你的令牌')
        print('  2) $env:GITEE_TOKEN="你的令牌" 然后 python tools/gitee_bulk_issue.py')
        return 1
    if len(token) < 20 or not re.match(r"^[A-Za-z0-9]+$", token):
        print("令牌看起来不对（长度 %d）。它应该是一长串英文字母和数字，没有空格和中文。" % len(token))
        print("请回 Gitee 重新复制一次：https://gitee.com/profile/personal_access_tokens")
        return 1

    if not os.path.exists(MANIFEST):
        print("找不到清单文件：%s（请在 SoftwareTesting-Portfolio 目录下运行）" % MANIFEST)
        return 1

    items = parse_manifest(MANIFEST)
    print("清单解析到 %d 条缺陷。" % len(items))
    # 对照表要覆盖整份清单，不能只用 --only 过滤后的子集，否则会把已建记录覆盖掉
    all_items = list(items)
    if args.only:
        want = {x.strip() for x in args.only.split(",") if x.strip()}
        items = [x for x in items if x[0] in want]
        print("按 --only 过滤后剩 %d 条。" % len(items))

    if args.dry_run:
        for bug_id, title, body, labels in items:
            print("\n--- %s ---\n标题：%s\n标签：%s\n正文长度：%d" % (bug_id, title, "、".join(labels), len(body)))
        print("\n[dry-run] 未调用任何写接口。")
        return 0

    print("\n步骤 1/3：检查标签")
    if not ensure_labels(token, args.dry_run):
        return 1

    print("\n步骤 2/3：读取已有 Issue（用于去重）")
    titles = existing_titles(token)
    print("  仓库当前已有 %d 条 Issue。" % len(titles))

    print("\n步骤 3/3：逐条创建")
    created, skipped, failed, pending = [], [], [], []
    for idx, (bug_id, title, body, labels) in enumerate(items):
        if title in titles:
            print("  已存在，跳过：%s" % bug_id)
            skipped.append(bug_id)
            continue
        # Gitee 的 Issue 写接口是 owner 级路径，仓库名放在 body 里，必须是 JSON
        status, resp = call_json(
            "POST",
            "/repos/%s/issues" % OWNER,
            {
                "access_token": token,
                "repo": REPO,
                "title": title,
                "body": body,
                "labels": ",".join(labels),
            },
        )
        if status in (200, 201) and isinstance(resp, dict) and "number" in resp:
            ident = resp.get("number")
            print("  创建成功：%s -> %s  %s" % (bug_id, ident, resp.get("html_url", "")))
            created.append((bug_id, ident, title, resp.get("html_url", "")))
        elif isinstance(resp, dict) and any("上限" in str(k) for k in resp):
            print("\n  ⚠ 已达今日额度（Gitee 每个账号每天限发 5 条 Issue）。")
            pending = items[idx:]
            print("  本轮未创建 %d 条，明天再跑一次本脚本会接着建（已建的自动跳过）。" % len(pending))
            for rest in pending:
                print("    待建 %s %s" % (rest[0], rest[1]))
            break
        else:
            print("  创建失败：%s -> %s %s" % (bug_id, status, str(resp)[:200]))
            failed.append((bug_id, status, str(resp)[:200]))
        time.sleep(0.6)

    print(
        "\n完成：成功 %d，已存在跳过 %d，失败 %d，待建 %d。"
        % (len(created), len(skipped), len(failed), len(pending))
    )

    write_report(token, all_items)

    if failed:
        print("\n以下条目失败，可加 --only 单独重试：")
        for bug_id, status, msg in failed:
            print("  %s -> %s %s" % (bug_id, status, msg))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
