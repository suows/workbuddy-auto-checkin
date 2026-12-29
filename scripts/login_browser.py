#!/usr/bin/env python3
"""在浏览器里登录 WorkBuddy，换取明文 refreshToken。

短信被限流（12155 或 HTTP 429）时用这条路。脚本打开官网登录页，
等你在页面上完成登录，再把 refreshToken 打到终端。不写文件，也不发短信。
"""

from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
import webbrowser
from typing import Any

LOGIN_BASES = (
    "https://www.codebuddy.cn",
    "https://www.workbuddy.cn",
)
STATE_PATH = "/v2/plugin/auth/state?platform=workbuddy"
TOKEN_PATH = "/v2/plugin/auth/token?state="
USER_AGENT = "WorkBuddy/5.8.3"
TIMEOUT_SECONDS = 20
POLL_SECONDS = 2
POLL_LIMIT = 150
PENDING_CODE = 11217


class LoginError(Exception):
    pass


def login_headers(domain: str) -> dict[str, str]:
    return {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "User-Agent": USER_AGENT,
        "X-Domain": domain,
        "X-No-Authorization": "true",
        "X-No-User-Id": "true",
        "X-No-Enterprise-Id": "true",
        "X-No-Department-Info": "true",
    }


def request_json(url: str, domain: str, method: str = "GET", payload: dict[str, Any] | None = None) -> dict[str, Any]:
    data = None if method == "GET" else json.dumps(payload or {}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=login_headers(domain), method=method)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace") if exc.fp else ""
        if not raw:
            raise LoginError(f"登录接口 HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise LoginError(f"网络错误：{exc.reason}") from exc
    try:
        body = json.loads(raw) if raw else {}
    except json.JSONDecodeError as exc:
        raise LoginError("登录接口没有返回 JSON") from exc
    if not isinstance(body, dict):
        raise LoginError("登录接口返回格式不对")
    return body


def _message(body: dict[str, Any]) -> str:
    for key in ("msg", "message"):
        value = body.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""


def _data(body: dict[str, Any]) -> dict[str, Any]:
    data = body.get("data")
    return data if isinstance(data, dict) else {}


def start_login() -> tuple[str, str, str]:
    """返回 (接口域名, state, 登录页地址)。"""
    last = "没有拿到登录链接"
    for base in LOGIN_BASES:
        domain = base.removeprefix("https://")
        try:
            body = request_json(f"{base}{STATE_PATH}", domain, method="POST", payload={})
        except LoginError as exc:
            last = str(exc)
            continue
        if body.get("code") not in {0, 200}:
            last = _message(body) or last
            continue
        data = _data(body)
        state = data.get("state")
        auth_url = data.get("authUrl")
        if isinstance(state, str) and state.strip() and isinstance(auth_url, str) and auth_url.startswith("https://"):
            return base, state.strip(), auth_url.strip()
        last = "登录接口没有返回登录页"
    raise LoginError(last)


def refresh_from_token_body(body: dict[str, Any]) -> str | None:
    """登录未完成时返回 None。完成时只交出带两个点的 refreshToken。"""
    if body.get("code") == PENDING_CODE:
        return None
    if body.get("code") not in {0, 200}:
        raise LoginError(_message(body) or "登录失败")
    data = _data(body)
    refresh = data.get("refreshToken") or data.get("refresh_token") or ""
    if not isinstance(refresh, str):
        raise LoginError("登录响应里没有明文令牌")
    refresh = refresh.strip()
    if refresh.count(".") != 2 or not refresh.startswith("eyJ"):
        raise LoginError("登录响应不是带两个点的令牌")
    return refresh


def wait_for_refresh(base: str, state: str) -> str:
    domain = base.removeprefix("https://")
    url = f"{base}{TOKEN_PATH}{state}"
    for _ in range(POLL_LIMIT):
        body = request_json(url, domain)
        refresh = refresh_from_token_body(body)
        if refresh:
            return refresh
        time.sleep(POLL_SECONDS)
    raise LoginError("5 分钟内没有完成登录，请重新运行")


def main(argv: list[str] | None = None) -> int:
    del argv
    try:
        base, state, auth_url = start_login()
        print("请在打开的页面登录。优先用微信扫码，先不要再点获取短信验证码。")
        print(auth_url)
        webbrowser.open(auth_url)
        refresh = wait_for_refresh(base, state)
    except LoginError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("把下面这一整行更新到 GitHub Secret WORKBUDDY_ACCESS_TOKEN。")
    print("不要发到聊天、Issue 或仓库里。")
    print(refresh)
    return 0


if __name__ == "__main__":
    sys.exit(main())
