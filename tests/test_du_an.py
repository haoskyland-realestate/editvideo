#!/usr/bin/env python3
"""Kho du-an/: mọi dự án đúng cấu trúc, JSON hợp lệ, không lộ thông tin cá nhân.

    python3 tests/test_du_an.py
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts", "du_an.py"), "kiem-tra"], capture_output=True, text=True)
print(r.stdout.strip())
assert r.returncode == 0, "du_an.py kiem-tra báo lỗi"

# không commit số định danh / CCCD (12 chữ số) hay số điện thoại di động VN vào du-an/
bad = re.compile(r"(?<!\d)(0\d{11}|0[35789]\d{8})(?!\d)")
for d, _, files in os.walk(os.path.join(ROOT, "du-an")):
    if "tep-goc" in d:
        continue
    for f in files:
        txt = open(os.path.join(d, f), encoding="utf-8").read()
        m = bad.search(txt)
        assert not m, f"{os.path.join(d, f)}: có chuỗi giống số định danh/điện thoại: {m.group()}"
print("OK test_du_an")
