#!/usr/bin/env python3
import json, re, unicodedata, sys
from pathlib import Path
def normalize(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('đ','d')) if unicodedata.category(c)!='Mn')
if len(sys.argv)<2:
    print('Dùng: python search.py "day cong bhyt"'); sys.exit(1)
q=normalize(' '.join(sys.argv[1:])); tokens=re.findall(r'\w+',q); rows=[]
for line in (Path(__file__).resolve().parent/'pages.jsonl').open(encoding='utf-8'):
    p=json.loads(line); t=p['search_text']; title=normalize(p['title']); score=10*(q in t)+3*sum(w in title for w in tokens)+sum(w in t for w in tokens)
    if score: rows.append((score,p))
for score,p in sorted(rows,key=lambda v:(-v[0],v[1]['id'],v[1]['page']))[:12]:
    print(f"[{score}] {p['title']} | Trang gốc {p['page']} | PDF tổng hợp {p['merged_page']}\n  {p['markdown']}\n  {p['image']}")
    print('  '+p['text'].replace('\n',' ')[:350]+'\n')
