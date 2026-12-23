# Lead calculator

A profit calculator for plumbing and HVAC contractors, for Paid Ads for Plumbers, a Google Ads agency run by Mike and Justin. It lives on a Showit website. The owner is a marketer, so explain changes in plain English and keep replies short.

## Files
- `src/index.html`: the only file to edit. Standalone page with all HTML, CSS and JavaScript.
- `build.py`: makes `dist/`. Never edit `dist/` by hand.
  - `dist/calculator.js`: loaded by Showit from GitHub Pages
  - `dist/showit-paste.txt`: fallback to paste straight into Showit
  - `dist/index.html`: standalone page
- `tests/test.py`: runs both builds inside a copy of Showit's layout at 1440, 1024 and 375px
- `docs/`: data sources and Showit steps

`build.py` finds pieces of `src/index.html` by matching text. If it fails after an edit, update the match.

## Where things are in the script
| Name | What it holds |
|---|---|
| `JOBS` | name, national price, cost share, trade (p or h), Search cost per lead, Search booking %, Search win % |
| `LSA` | Local Services cost per lead, booking %, win %, by trade |
| `ST`, `REG` | state price index and lead cost, and regional lead cost |
| `PL` | plan names, monthly fees, descriptions |
| `CH` | ad types and starting budgets |
| `avg()` | picks the starting numbers |
| `calc()` | does the math |
| `draw()`, `pipe()` | update the page and the pipe picture |

The phone number appears in several places. Search for `2672344130` and `234-4130`.

## The math
leads = ad spend / cost per lead. booked = leads x booking %. paid = booked x win %.
profit = paid x (price - job cost) - ad spend - our fee. Overhead and taxes are not included, and the page says so.

## Showit facts
- Code goes in an Embed Code box. Showit puts it straight in the page, not in an iframe.
- The box and section have fixed heights. The end of `build.py` stretches `.shwt-element` and `.shwt-canvas` to fit. Those class names were read from the live preview in Dec 2026 and could change.
- Shadow DOM keeps the site's styles and the calculator's apart. Keep it.
- The site already loads the Archivo font.
- This has been tested in a copy of the layout, NOT in Showit itself.
- No public Showit API was found, so design changes in Showit are made by the owner.

## Job mix (built Dec 2026)
Not every caller wants the job that was picked. For the big jobs (`heater`, `sewer`, `ac`, `furnace`) the rest turn into a smaller job: plumbing repair for heater and sewer, AC repair for ac and furnace. `SMALL` maps big job to small job; `mini()` prices the small job from the same state-adjusted averages.

- `mx` is the share of Local Services callers who want the big job, `mx2` the share of Search callers. Both default to 50, the owner's estimate. Both are editable under "Fine-tune the details" and labeled as an estimate.
- `calc()` splits leads per channel (`lA`, `lB`), applies the blended booking and win rates, then splits paid customers into `pb` (big) and `ps` (small).
- `gross = pb x big margin + ps x small margin`. `net = gross - ads - fee`. `ma` is the average margin per paid customer.
- Set both shares to 100 and the math reduces to the old every-lead-wants-the-big-job model. `tests/test.py` checks this.
- Headline, leak buttons, bucket level, copied results and the text message all run off the mix.

## Voice
Talk like a helpful person to a tired plumber. Short words, no ad jargon, no blame. Say "could make", never "will make". If ads don't pay off, say so.

## Before calling anything done
Run the build and tests, then look at screenshots at desktop and phone width.
