#!/usr/bin/env python3
"""
Lightweight validator for parsed-apis markdown report.
Checks core sections and simple table presence.
"""

from pathlib import Path
import sys


REQUIRED_MARKERS = [
    "## 汇总",
    "## 接口总览",
    "## 参数映射",
    "## Header / 鉴权映射",
    "## 响应断言映射",
    "## 未完全解析项",
]


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_parsed_apis.py <parsed-apis.md>")
        return 2

    target = Path(sys.argv[1])
    if not target.exists():
        print(f"[ERROR] File not found: {target}")
        return 2

    content = target.read_text(encoding="utf-8")
    missing = [m for m in REQUIRED_MARKERS if m not in content]
    if missing:
        print("[ERROR] Missing required sections:")
        for item in missing:
            print(f" - {item}")
        return 1

    if "| # | 方法 | 路径 |" not in content:
        print("[ERROR] 接口总览表头缺失。")
        return 1

    print("[OK] parsed-apis.md structure looks valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
