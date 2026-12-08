#!/usr/bin/env python3
"""Turn the file the Word Bank page uploads ("☁ Send to offline app") into mydata.json for this site.

Usage: push_mydata.py CONTAINER.mp4 SHA256 REPO_FOLDER
The page packs its synced personal data (CS.dump(): Ask history, word notes, study cards, marks, pins,
favorite conversations, positions, Inbox, My English favorites) as JSON, gzips it, and stores it inside
an MP4 box ('mdat', after the magic b'WBMYDATA1\\n') because the artifact's file store takes MP4 but no
JSON over a few MB and no gzip. This script checks the SHA-256, unpacks it, checks the JSON and writes
REPO_FOLDER/mydata.json. The offline app merges mydata.json on every online start (newest wins).
Standard library only. Prints one line: stores, items, bytes.
"""
import gzip, hashlib, json, struct, sys

src, want, repo = sys.argv[1:4]
b = open(src, 'rb').read()
if hashlib.sha256(b).hexdigest() != want.lower():
    sys.exit('sha256 does not match: the upload is incomplete or a different file')
i, data = 0, None
while i + 8 <= len(b):
    n, t = struct.unpack('>I4s', b[i:i + 8])
    if n < 8:
        break
    if t == b'mdat':
        data = b[i + 8:i + n]
        break
    i += n
MAG = b'WBMYDATA1\n'
if not data or not data.startswith(MAG):
    sys.exit('no Word Bank data inside this file')
o = json.loads(gzip.decompress(data[len(MAG):]).decode('utf-8'))
if o.get('app') != 'ielts-word-bank' or o.get('kind') != 'my-data' or not isinstance(o.get('cs'), dict):
    sys.exit('not a Word Bank my-data file')
out = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
open(repo.rstrip('/') + '/mydata.json', 'w', encoding='utf-8').write(out)
items = sum(len((v or {}).get('items') or {}) for v in o['cs'].values())
print(f"mydata.json: {len(o['cs'])} stores, {items} items, {len(out.encode())} bytes, exported {o.get('at')}")
