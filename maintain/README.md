# maintain/

- `push_mydata.py` — used by the scheduled task "Word Bank: send my data to the offline app": the Word Bank page on
  claude.ai ("☁ Send to offline app") uploads the personal data it syncs (Ask history, word notes, study cards, learned
  marks, pins, favorite conversations, positions, Inbox) packed in an MP4 box; the task reads it, this script unpacks
  it to `mydata.json`, and the task commits it. The app merges `mydata.json` each time it starts online (newest wins).
- The full maintenance kit (data format, rules, build tools, recovery steps) is in the private backup
  `kangjiancheng/imart-study` → `notes/04-english-learning/07-ielts-word-bank/` (start with `MAINTAIN.md`);
  this site is rebuilt from it with `tools/wb_pages.py`.
