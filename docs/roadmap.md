# Grinch Scavenger Hunt Map Builder — Roadmap

What's next, updated December 9, 2026. Item numbers are stable (commits say "roadmap #N"); new items get new numbers. Each row names the session that owns it ([sessions](sessions.md)). Effort: S = a day or two, M = about a week, L = more.

## Now

| # | Item | Owner | Effort |
|---|---|---|---|
| 1 | **Done** (Dec 9). Host on GitHub Pages: https://dianacoronado.github.io/grinch-hunt-builder/ | Implementation | S |
| 2 | Download a PDF from the live site and do a real Staples test print (Letter, Landscape, Scale to Fit OFF); check the punch reaches every circle | Diana; **Bug and print check** to list what to look at | S |
| 3 | The Pages workflow's actions run on Node 20, which GitHub is retiring: move to the current major versions (checkout@v5, setup-python, configure-pages, upload-pages-artifact, deploy-pages) | Implementation | S |

## Next: easier for first-time volunteers (UX and planning, Dec 9)

Reviewed the live site as a first-time volunteer. The mockup is [mockups/guided-flow.html](mockups/guided-flow.html): open it in a browser (it is a static page, not the real site). Each row below needs Diana's OK before Implementation builds it, then a test with one real retired volunteer before the push.

| # | Item | Owner | Effort |
|---|---|---|---|
| 4 | **Kept** (in the reverted page). **Sheet preview is at the very bottom of the page on tablets and small laptops (about 1024 px wide).** Show it beside or above the form at that width too. Do this even if the guided flow (#5) never happens | Implementation | S |
| 5 | **Dropped Dec 15** (Diana: too complicated). **Guided flow, one question per screen** (welcome, 10 stops one at a time, words, check, print and save): big text, Back and Next, progress bar, no icon-only buttons, "Skip to the words" on each stop. Open question: how to show the real sheet on each screen without long phone screens | UX and planning (design), then Implementation | L |
| 6 | **Parked Dec 15, pending Diana's decision** (not in the reverted page; code is in git). **Forgiving hours parser:** accepts 24-hour time (13:00–20:00), "1pm to 8pm", "1 p.m.", "noon", and shows it back ("I read that as 1:00–8:00 PM", "I guessed afternoon, is this right?") with a "Yes, use that" button. Never changes the text silently. Use one hours format everywhere (with AM or PM). Reuse for event hours and prize turn-in time. Reference code is in the mockup; known wrinkle: `5-2` reads as 5:00 AM–2:00 PM. Old saved files must still load (`sanitize()`) | Implementation; **Bug and print check** to test odd inputs | M |
| 7 | **Parked Dec 15, pending Diana's decision** (not in the reverted page; code is in git). **Plainer save and start-over wording:** "Save a copy on this computer" and "Open a copy I saved before" instead of "Save my changes" and "Open saved changes"; "Start over" becomes a small link that asks before erasing. Check what Start over does today and whether it already asks | Implementation | S |
| 8 | **Dropped Dec 15** (Diana: too complicated). **Tuck away "Move a stop on the map"** behind one line ("A stop moved to a different place on the map?") and the 13 picture choices behind "Change the picture". Needed only if the guided flow (#5) is not built | Implementation | S |
| 9 | **Kept** (in the reverted page, as a "Get the print file" button at the top). **Print file reachable from the first screen.** Diana asked (Dec 15): "make the download box visible from the home page". Proposal: a fourth big button on the welcome screen, "I only need the print file" (goes straight to the print step, with the fit check still run first), plus a "Get the print file" button that stays visible in the page header on every step. Needs Diana to confirm which she wants (button on welcome, always-visible header button, or both) | UX and planning (confirm), then Implementation | S |
| 10 | **Dropped Dec 15** (Diana: too complicated). **Back and Next always on screen.** On a phone Next sits about 1,100 px down the page, so every one of the 10 stops needs a scroll; at 1280 × 800 it sits right at the bottom edge. Pin a Back / Next bar to the bottom of the screen on every step. Found in the Dec 15 design review | Implementation | S |
| 11 | **Dropped Dec 15** (Diana: too complicated). **Give the form more room on phones.** The pinned header, sheet and two buttons use about 40% of an 812 px screen before the first box. Shorten the header on the guided steps (its line "press the red button to get the file" is also out of date now; say "One step at a time. Your changes show on the sheet."), and show the sheet smaller or collapsed until asked | Implementation | S |
| 12 | **Dropped Dec 15** (Diana: too complicated). **Pick the little picture by looking at it,** not from a drop-down of 13 words ("Dip bowl", "Paint palette"). Show a grid of the actual pictures with the current one ringed | Implementation | M |
| 13 | **Dropped Dec 15** (Diana: too complicated). **"See the sheet bigger" on laptops too.** On a 1280 px screen the sheet is about 480 px wide and the stop names are about 7 px tall, so a volunteer can't proofread spelling on it. Also: the progress bar says "Stop 1 of 10" but the flow has about 13 steps; either count all steps or label the bar as stops only; the 15 px caption under the sheet is under the 16 px minimum | Implementation | S |
