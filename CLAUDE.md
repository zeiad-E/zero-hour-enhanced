# Zero Hour modernisation

Read `docs/PLAN.md` first: main goal, fixed rules, phase order, open decisions. Keep its checkboxes and log current.

- Work one phase and one item at a time; show an in-game before/after before going on.
- Measure speed before and after every change (`tools/perf`), at high and weak settings.
- Never commit EA game files (`.big`, `.w3d`, original maps) or anything in `backup/` and `play/`.
- Never push, open PRs or comment on the upstream engine repository.
