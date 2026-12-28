# Agent guide: IELTS Word Bank

Read this first, whatever agent or account you are.

## Where things are

- This public repo is the **built** offline app: <https://kangjiancheng.github.io/imart-english/>.
- The source and full rules are in private `kangjiancheng/imart-study`,
  `notes/04-english-learning/07-ielts-word-bank/`.

## Read before working

In `imart-study`: `MAINTAIN.md`, then `src/AGENT_PLAYBOOK.md`, `src/README.md`, `src/WORKFLOW.md`,
and the `*_RULES.md` file for the task. If you cannot read them, say so before changing content.

## Every task

1. Review the material for grammar, naturalness, logic and facts before adding it. American English first.
2. Add it in the existing format and section.
3. Make content changes in the source first, then rebuild this repo with `tools/wb_site_sync.py`. Do not hand-edit app data here.
4. Test before saying it is done. Say plainly what you did not test.
5. Add an entry to the top of `CHANGELOG.md` (`## YYYY-MM-DD`, what changed and why), in the same commit.
   Follow `imart-study`'s own `AGENT.md` when committing there.
6. Reply briefly in plain English: what changed and what to check.

## Always commit and push

After any change to the artifact, the code, or the words and explanations (new or refined), commit and push
to the matching repo (and the source backup in `imart-study`) without asking. Verify the push.

## Never

- Write tokens, passwords or private personal details into this repo.
- Claim something was pushed or published without checking.

To move to a new account, see `MIGRATION.md`.

## Sync

The claude.ai page writes `mydata.json` to the **`data` branch** itself (connector "GitHub MCP Server").
The offline app reads that branch, not `main`. To sync by hand: tap "Sync to GitHub now" in the page,
or build the file with `maintain/sync_mydata.py` and push it to `data`.
