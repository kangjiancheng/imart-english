# Moving to another Claude account

Use this if the current Claude account is disabled or you switch accounts.
Never put a password or access token in this repo: it is public.

## What does not depend on a Claude account

- **Live app:** <https://kangjiancheng.github.io/imart-english/> (GitHub Pages).
- **This repo:** the built app, data and audio. Built output; rebuild from the source below instead of hand-editing.
- **Source and full backup:** private repo `kangjiancheng/imart-study`, folder
  `notes/04-english-learning/07-ielts-word-bank/`.

Keep the GitHub account safe: both repos live there.

## Do this now, while the old account still works

1. In the Claude artifact page, use **My data → export** and keep the file privately.
2. Check that `mydata.json` here and the backup in `imart-study` are up to date.
3. Stop relying on the old account's scheduled task "Word Bank: send my data to the offline app". It ends with that account.

Data that was never exported or synced cannot be recovered from these repos.

## Set up the new account

1. Connect GitHub (the GitHub integration) and allow `imart-english` and `imart-study`.
2. Start a chat with this request:

   > Read imart-study `notes/04-english-learning/07-ielts-word-bank/MAINTAIN.md` and follow section 4 (Recovery)
   > to publish a new private artifact. Then tell me the new URL and what did not carry over.

3. In the new artifact, use **My data → import** with your exported file.
4. Record the new artifact URL in `MAINTAIN.md` and the files it lists.

Publishing needs Artifact tools with the capabilities listed in `MAINTAIN.md`; check they are available on the new account.
The GitHub integration reads files only. Pushing needs a new short-lived token limited to these repos.

## Deploy the offline app

1. Follow `MAINTAIN.md` to make the work folder.
2. Build: `python3 tools/wb_pages.py WORK_FOLDER FONTS_FOLDER OUT_FOLDER`.
3. Copy the output into this repo (keep `MIGRATION.md` and `maintain/`), commit and push `main`.
4. Open the live app and check that it updated.

The offline app has no Ask Claude, Analyze or cloud sync.
