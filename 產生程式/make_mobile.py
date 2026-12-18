#!/usr/bin/env python3
"""由 index.html（電腦版，唯一來源）產生 m.html（手機版）。
用法：python3 產生程式/make_mobile.py   （在 repo 根目錄執行）
改版時只改 index.html，再執行本程式，兩版就保持一致。"""
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text(encoding='utf-8')
assert 'data-view="d"' in s, 'index.html 缺少 data-view="d"'
m = s.replace('data-view="d"', 'data-view="m"', 1)
m = m.replace('<title>督導管理系統 — 訪頻達成</title>', '<title>督導管理系統 — 訪頻達成（手機版）</title>', 1)
(root / 'm.html').write_text(m, encoding='utf-8')
print('m.html 已產生', len(m), 'bytes')
