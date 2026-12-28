# Changelog

Changes made by Claude agents, newest first. The rule is in `CLAUDE.md`.
Earlier history is in `git log`.

## 2026-12-27

- Rewrote `MIGRATION.md` with the connector setup, restore order and checks.
- Added the always-commit-and-push rule to `AGENTS.md`.
- Sync from the claude.ai page confirmed working.
- The page now syncs automatically only after one manual sync, so an empty new page cannot overwrite saved data.

## 2026-12-26

- The claude.ai page now syncs saved data to the `data` branch automatically (not yet tested in the browser). The earlier manual sync to `main` was not what the offline app reads.
- Synced Ask history, analyses and other saved data to `mydata.json`; added `maintain/sync_mydata.py` and the sync steps.
- Added `AGENTS.md` as the shared guide for all agents; `CLAUDE.md` now points to it.
- Updated the rebuild steps in `MIGRATION.md`.
- Added `CHANGELOG.md` and `CLAUDE.md` so every agent update is recorded.
- Added `MIGRATION.md`, a guide to moving to another Claude account (commit `f2bb12f`).
