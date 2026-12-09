# Implementation handoff (Dec 9)

Only what is open.

- **Roadmap #4-#7 built locally, NOT pushed.** Needs: Bug and print check on odd hours inputs and old saved files; one real retired volunteer; Diana's yes to push, given in this session.
- Choices made: guided flow is the default; "Show all the boxes on one page" link keeps the old single-page form. Sheet stays visible on every screen (sticky, compact on phones, with blue outline; full size on the check screen). Default hours now carry AM/PM (`1:00–8:00 PM`), so the printed default sheet changed slightly. Any hours not in that exact form raise a red "needs a check" item (PDF still downloadable after the confirm).
- Tests: `python tests/smoke_test.py` needs `pip install playwright` and `CHROME_PATH` set to Chrome on this PC.
- Not done: #8 (skipped by design), roadmap #3 (Node 20 actions), keyboard focus move to the heading on each screen change.
