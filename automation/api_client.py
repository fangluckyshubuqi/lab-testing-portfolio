"""公共请求封装：统一 URL 拼接、请求头、超时与日志。"""
import requests
from config import BASE_URL, TIMEOUT


class ApiClient:
    def __init__(self, token=None):
        self.session = requests.Session()
        self.base_url = BASE_URL.rstrip("/")
        if token:
            self.session.headers.update({"token": token})
        # Content-Type 统一，项目前端即如此设置
        self.session.headers.update({"Content-Type": "application/json;charset=utf-8"})

    def _url(self, path):
        return f"{self.base_url}{path}"

    def get(self, path, params=None, **kwargs):
        return self.session.get(self._url(path), params=params, timeout=TIMEOUT, **kwargs)

    def post(self, path, json=None, **kwargs):
        return self.session.post(self._url(path), json=json, timeout=TIMEOUT, **kwargs)

    def put(self, path, json=None, **kwargs):
        return self.session.put(self._url(path), json=json, timeout=TIMEOUT, **kwargs)

    def delete(self, path, **kwargs):
        return self.session.delete(self._url(path), timeout=TIMEOUT, **kwargs)

    @staticmethod
    def json_of(resp):
        """安全解析 JSON，解析失败时返回原始文本便于排查。"""
        try:
            return resp.json()
        except ValueError:
            return {"_raw": resp.text}


def assert_code(resp, expected_code, expect_msg=None):
    """断言返回码，并校验统一返回结构。"""
    data = ApiClient.json_of(resp)
    assert resp.status_code == 200, f"HTTP 状态码异常：{resp.status_code}, body={data}"
    assert "code" in data, f"返回缺少 code 字段：{data}"
    assert data["code"] == expected_code, (
        f"期望 code={expected_code}，实际={data.get('code')}，msg={data.get('msg')}，body={data}"
    )
    if expect_msg is not None:
        assert data.get("msg") == expect_msg, f"期望 msg={expect_msg}，实际={data.get('msg')}"
    return data
