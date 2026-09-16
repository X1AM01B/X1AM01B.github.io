#!/usr/bin/env python3
"""生成登录页所需的 PBKDF2-SHA256 哈希。

用法：
    python3 tools/hash-password.py "你的新密码"

把输出的哈希贴到 index.html 里 CONFIG.USER_HASH / CONFIG.PASS_HASH 即可。
SALT 不用改（除非你想换一个：python3 -c "import secrets;print(secrets.token_hex(16))"）。

必须与页面里的 WebCrypto 实现完全一致：
    PBKDF2-HMAC-SHA256, salt = bytes.fromhex(SALT), iterations = ITERATIONS, dkLen = 32 字节, 输出小写 hex
"""
import hashlib
import sys

SALT = "ced59f3f8d29fbb0f8280433027d3200"
ITERATIONS = 210000


def derive(password: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(SALT), ITERATIONS, 32
    ).hex()


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    password = sys.argv[1]
    if len(password) < 8:
        print("警告：密码短于 8 位，公开仓库里的哈希容易被暴力破解。\n", file=sys.stderr)
    print(f"SALT        = {SALT}")
    print(f"ITERATIONS  = {ITERATIONS}")
    print(f"HASH        = {derive(password)}")
    print("\n把 HASH 填到 index.html 的 CONFIG.USER_HASH（用户名）或 CONFIG.PASS_HASH（密码）。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
