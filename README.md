# Grinch Scavenger Hunt – Map Builder

A one-page web tool that lets JingleFest volunteers update the Grinch Scavenger Hunt punch sheet
(stop names, hours, pictures, event times, instructions) and download a print-ready PDF for Staples.
It is a single self-contained HTML file: no server, no database, no login.

**Live site:** https://dianacoronado.github.io/grinch-hunt-builder/

## Repository layout

| Path | What it is |
| --- | --- |
| `src/template.html` | The builder: HTML, CSS and all drawing/PDF code. Edit this. |
| `src/geo.json` | Traced map geometry of Dunstable town center (buildings, Route 113, side streets). Do not hand-edit. |
| `src/fonts/*.b64` | Offline fallback subsets of Chewy and Nunito (Google Fonts, SIL Open Font License). |
| `scripts/build.py` | Inlines the map and fonts into `site/index.html`. |
| `site/index.html` | The built page that gets hosted. Generated; rebuild after editing `src/`. |
| `tests/smoke_test.py` | Playwright checks: warnings, punch-count check, PDF size, phone layout. |
| `.github/workflows/pages.yml` | Deploys `site/` to GitHub Pages on every push to `main`. |
| `infra/` | Optional AWS hosting with CDK (private S3 bucket + CloudFront). |

## Build and test

```bash
python3 scripts/build.py                      # writes site/index.html
pip install playwright && python -m playwright install chromium
python3 tests/smoke_test.py                   # or: CHROME_PATH=/path/to/chrome python3 tests/smoke_test.py
```

Open `site/index.html` in a browser to try it locally.

## Hosting option A: GitHub Pages (free, simplest)

1. Push this repository to GitHub.
2. Settings → Pages → Build and deployment → Source: **GitHub Actions**.
3. Push to `main` (or run the workflow by hand). The URL appears in the workflow run, usually `https://<user>.github.io/<repo>/`.

## Hosting option B: AWS (S3 + CloudFront via CDK)

```bash
python3 scripts/build.py
cd infra
npm install
npx cdk bootstrap        # once per account/region
npx cdk deploy           # prints SiteUrl (https://xxxx.cloudfront.net)
```

The stack keeps the bucket private (Origin Access Control), forces HTTPS, versions objects and caches for 5 minutes,
so a redeploy shows up quickly. The bucket is retained if the stack is destroyed. A custom domain
(Route 53 + ACM certificate in us-east-1) is not set up; add it to `infra/lib/site-stack.ts` if wanted.

## Print rules the builder enforces (do not break these)

- Sheet is US Letter landscape, 11 × 8.5 in; the PDF is one page at 300 dpi.
- Punch circles are centered **3/8 in (36 px at 96 px/in)** from the paper edge. The committee's tree-shaped craft
  punch only reaches 1/8–1/2 in from the edge.
- Staples settings: Letter, Landscape, **Scale to Fit OFF**, white 110 lb cardstock. Scale to Fit moves the circles out of reach.
- Every text field has a fit check; the punch count must match in the green box, step 3 and the red banner.

## Saved changes

Edits autosave in the visitor's browser (localStorage). **Save my changes** downloads a JSON file;
**Open saved changes** loads it. Hand that JSON to whoever runs the hunt next year.
