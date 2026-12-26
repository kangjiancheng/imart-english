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

## Never

- Write tokens, passwords or private personal details into this repo.
- Claim something was pushed or published without checking.

To move to a new account, see `MIGRATION.md`.

## When asked to "sync"

1. In the Claude artifact "IELTS Word Bank", get your user id (`db_whoami`), then list the collection
   `data/users/<id>` to a file (`db_list` with `as_file`, limit 1000; follow any next page).
2. Run `python3 maintain/sync_mydata.py THAT_FILE .`
3. Add a `CHANGELOG.md` entry, commit `mydata.json`, push `main`, and report what was added.
