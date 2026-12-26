#!/usr/bin/env python3
"""Merge the Word Bank page's saved data into mydata.json (newest wins; nothing old is dropped).

Usage: sync_mydata.py DB_LIST_FILE REPO_FOLDER
DB_LIST_FILE: saved result of listing the artifact database collection data/users/<your id>
(one JSON object per line). Standard library only.
"""
import json, sys, time

WIPE = {1794072596623, 1794236878904}  # reset markers the page ignores
src, repo = sys.argv[1:3]
path = repo.rstrip('/') + '/mydata.json'
out = json.load(open(path, encoding='utf-8'))
added, changed, removed, stores = {}, {}, {}, 0
for line in open(src, encoding='utf-8'):
    if '{"' not in line:
        continue
    doc = json.JSONDecoder().raw_decode(line[line.index('{"'):])[0]
    name, r = doc['id'], doc['data']
    if 'items' not in r:
        continue
    stores += 1
    m = out['cs'].setdefault(name, {'items': {}, 't': {}, 'del': {}})
    ri, rt, rd = r.get('items') or {}, r.get('t') or {}, r.get('del') or {}
    for k in set(ri) | set(rd):
        lt = m['t'].get(k, 0) if k in m['items'] else -1
        ld = m['del'].get(k, -1)
        T = rt.get(k, 0) if k in ri else -1
        D = rd.get(k, -1)
        if D in WIPE and D >= T and k in m['items']:
            continue
        if max(T, D) <= max(lt, ld):
            continue
        if T >= D:
            if k not in m['items']:
                added[name] = added.get(name, 0) + 1
            elif m['items'][k] != ri[k]:
                changed[name] = changed.get(name, 0) + 1
            m['items'][k], m['t'][k] = ri[k], T
            m['del'].pop(k, None)
        else:
            if m['items'].pop(k, None) is not None:
                removed[name] = removed.get(name, 0) + 1
            m['t'].pop(k, None)
            m['del'][k] = D
if not stores:
    sys.exit('no data found: nothing written')
out['at'] = int(time.time() * 1000)
json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('added', added, '\nchanged', changed, '\nremoved', removed)
