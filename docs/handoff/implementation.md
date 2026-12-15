# Implementation handoff (Dec 9)

Only what is open.

- **Roadmap #4-#7 pushed Dec 9** after Bug and print check passed (its 2 hours bugs fixed). Still needs one real retired volunteer test. Stop hours now drop ":00" (1–8 PM); event/turn-in keep 1:00–8:00 PM. Known limit: "10:30 AM–12:30 PM" is too long for a stop box. "All day"/"Closed" stay red.
- Choices made: guided flow is the default; "Show all the boxes on one page" link keeps the old single-page form. Sheet stays visible on every screen (sticky, compact on phones, with blue outline; full size on the check screen). Default hours now carry AM/PM (`1:00–8:00 PM`), so the printed default sheet changed slightly. Any hours not in that exact form raise a red "needs a check" item (PDF still downloadable after the confirm).
- Tests: `python tests/smoke_test.py` needs `pip install playwright` and `CHROME_PATH` set to Chrome on this PC.
- Not done: #8 (skipped by design), roadmap #3 (Node 20 actions), keyboard focus move to the heading on each screen change.
- **Roadmap #9 built and pushed (Dec 15)**: "I only need the print file" on the welcome screen and a "Get the print file" button in the header on every screen. Both go to the check screen if anything is red, else straight to the print step. Needs Diana's yes to push, given in this session.
- **Roadmap #10-#13 built locally (Dec 15), NOT pushed**: pinned Back/Next bar; shorter phone header and sheet at 24% of screen height; picture grid (inside "Change the picture") replaces the drop-down; "See the sheet bigger" on laptops; progress "Step n of 13"; captions 16 px. Needs Diana's yes to push, given in this session.
