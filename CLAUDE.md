# Grinch Scavenger Hunt – Map Builder

Single-file web tool used by volunteers (many retired, not technical) to update the JingleFest
Grinch Scavenger Hunt punch sheet and download a print-ready PDF. Owner: Diana. Users: town festival committee.

## Sessions

Several Claude sessions share this checkout. Read `docs/sessions.md` for which session does what, and keep your
handoff note at `docs/handoff/<session>.md` current. After a `/clear`, start from that note and the roadmap rows
(`docs/roadmap.md`) with your name on them. Only Implementation pushes; a push to `main` deploys the live site.

## How the code works

- `src/template.html` holds everything: UI, canvas drawing of the 11 × 8.5 in sheet in 96-px design units
  (W=1056, H=816), and a tiny hand-written PDF writer that embeds a 300-dpi JPEG of the sheet.
- `scripts/build.py` replaces `__GEO__`, `__CHEWY__`, `__NUNITO__` to produce `site/index.html`. Always rebuild after editing `src/`.
- Map geometry in `src/geo.json` was traced from a Google Maps view of Dunstable, MA town center and checked
  against real addresses. Landmark labels and positions live in `LANDMARKS` in the template. Do not move them.
- Data model (`DEFAULTS` in the template): `eventLine`, `texts` (badge, steps, banner, eventDay, eventHours, turnIn),
  and 10 `stops` (name, hours, icon, x/y in map coordinates, `left` = picture bubble side).
  `sanitize()` must keep loading older saved JSON files; add new keys with defaults, never rename existing ones.

## Hard constraints (physical printing; do not change without re-testing a real print)

- Punch target circles: center 36 px (3/8 in) from the paper edge, radius 16 px. The tree craft punch reaches 1/8–1/2 in.
- Nothing important within ~0.2 in of the edge (Staples copiers leave a white margin; Scale to Fit must be OFF).
- Fonts: Chewy (display) and Nunito 500–900 from Google Fonts, with embedded subset fallbacks. Canvas text waits for fonts.
- Every editable field needs a visible fit warning; the PDF button asks before exporting with warnings.

## UX rules

- Plain language, labels describe where things appear on the sheet, 44 px+ touch targets, 16 px+ inputs.
- Focusing a field outlines the matching region of the preview in blue (`REGIONS` / `focusKey`); never draw that in the PDF.
- Mobile: preview pinned at top, "See the sheet bigger" overlay, tap-to-place stops in the overlay.

## Before committing

```bash
python3 scripts/build.py && python3 tests/smoke_test.py
```
