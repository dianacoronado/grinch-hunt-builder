# Implementation handoff (Dec 15)

Only what is open.

- **Reverted locally, NOT pushed (Dec 15).** Diana: "Original page + download". `src/template.html` is the one-page version from 231f113 plus two things: a "Get the print file" button at the top (runs the same fit check and "download anyway?" question as the red button; roadmap #9) and the sheet beside the form at ~1024 px (#4). `tests/smoke_test.py` is back to the original plus tests for those two and for old saved files. Live site is still the guided flow (`7094c2f`) until Diana says yes to push, in this session.
- Left out for now, pending Diana: hours parser (#6) and "Save a copy..." wording / Start over link (#7). Code is in git: parser at `1679699`, guided flow at `7094c2f`.
- Dropped: #5, #8, #10-#13.
- Old saved files (including any saved during the guided flow) load: same data format.
