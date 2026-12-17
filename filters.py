# -*- coding: utf-8 -*-
"""Area Island: 1091 + Limited"""
import re
PAT = re.compile(r"1091|HERO|Limited|限定|オリカラ", re.I)
def is_wanted(item):
    name = item.get("name") or item.get("title") or ""
    return bool(PAT.search(name))
def is_accessory(name): return False
def classify(name): return ["1091/Limited"] if PAT.search(name or "") else []
def is_interesting(name): return bool(PAT.search(name or ""))
