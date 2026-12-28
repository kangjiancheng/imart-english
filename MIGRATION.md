# Moving to a new Claude account

Updated 2026-12-27. Never put a password or token in this repo: it is public.

## Where everything lives

| What | Where | Needs Claude? |
|---|---|---|
| Offline app | <https://kangjiancheng.github.io/imart-english/> | No |
| Saved data (Ask history, favorites, notes, pins) | `mydata.json` on the **`data` branch** of this repo | No |
| Source and full backup | private `kangjiancheng/imart-study`, `notes/04-english-learning/07-ielts-word-bank/` | No |
| Online page with Ask Claude | a private artifact in one Claude account | **Yes: publish it again** |

## Before leaving an account (if it still works)

1. In the page, open **My data**, tap **Sync to GitHub now**, and wait for the check mark.
2. Note the item count. Optionally tap **Export** and keep the file privately.

Unsynced data is lost if the account is closed.

## Set up the new account, in this order

1. **Connector.** Add a custom connector named exactly `GitHub MCP Server`, URL `https://api.githubcopilot.com/mcp/`, and connect.
2. **Write access.** Install <https://github.com/apps/claude-github-mcp-connector/installations/new> on `imart-english` and `imart-study`. If Claude then shows "Error Starting Authentication" but the connector is connected, ignore it. Without this step writes fail with `403`.
3. **Source access.** Create a fine-grained token for `imart-study` only, **Contents: Read-only**, 1 day. Delete it after step 4.
4. **Publish.** In a new chat, send:

   > Read AGENTS.md and MIGRATION.md in kangjiancheng/imart-english. Then follow section 4 of MAINTAIN.md in imart-study to publish a new private artifact. Also declare the mcp capability: server "GitHub MCP Server", tool push_files. Tell me what did not carry over.

5. **Restore data first.** Download [mydata.json from the data branch](https://raw.githubusercontent.com/kangjiancheng/imart-english/data/mydata.json). In the new page, use **My data > Import**.
6. **Then sync.** Check the counts, tap **Sync to GitHub now** and allow the connector. **Never sync before importing:** it replaces the saved file with the new page's data (older copies stay in the `data` branch history).
7. Record the new page URL in `MAINTAIN.md`.

## Check it worked

- Ask Claude answers in the new page.
- A new commit "my data from claude.ai" appears on the `data` branch.
- The offline app shows the new entry after an online reload.

## Rebuild the offline app (only after content changes)

From the backup folder in `imart-study`, run `python3 tools/wb_site_sync.py BACKUP_FOLDER SITE_CLONE`, then commit and push `main`.

## Limits

- Sync runs only while the page is open and online.
- The offline app has no Ask Claude, Analyze or sync to GitHub.
- These migration steps have not been run end to end on a new account.
