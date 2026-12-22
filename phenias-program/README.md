# Phenias Program

Marketing site for **Phenias Program, powered by Catan Strategy Group**: software that finds Harris County single-family homes valued above similar homes, prices the tax at stake, and gives licensed agents the numbers for a protest.

One static page, no build step: `index.html` (CSS inline, fonts from Google Fonts).

## Preview

Open `index.html` in a browser, or run `python3 -m http.server -d phenias-program 8000` and visit http://localhost:8000.

## Publish

The folder is plain static files, so any static host works:

- **Vercel or Cloudflare Pages:** import the repo and set the root directory to `phenias-program`. No build command.
- **GitHub Pages:** Pages only serves the repo root or `/docs`. Put these files in a dedicated repo (or rename the folder to `docs`).

## Before it goes public

- **Contact details:** the phone number is the one you gave me, and `catansg.com` is assumed from the email domain. Change both in the Contact section if wrong.
- **Legal wording:** the "For agents" section and its TDLR note are my reading of summaries of Occupations Code ch. 1152. Have TDLR or a lawyer confirm it, and confirm whether an evidence-building tool makes the vendor a consultant.
- **Status labels:** Evidence sheet and Owner intake are marked "In development" because they are not built yet. Change the label when they ship.
- **Sample homes:** the five homes in the "proof" section, their comparison homes and every number are made up and stamped as samples. The page works out the adjusted values, median, gap and yearly tax itself from the raw figures in the `HOMES` list in `index.html`, so edit those to change the example. Do not swap in real owners' homes without thinking through privacy.

## Where the figures come from

HCAD public data files, tax year 2026, single-family homes (state class A1):

| Figure | How it was worked out |
|---|---|
| 1,157,624 homes | Single-family accounts in `real_acct.txt` |
| 63% never protested | 732,768 of those homes have no record in `arb_protest_real.txt` |
| 84% won a lower value | Of single-family protests filed by an agent and decided in 2026, the share whose final appraised value was below the noticed value (`arb_hearings_real.txt`) |

Re-run these in April when HCAD posts 2027 values. The screening method and file notes are in `../property-tax/SYSTEM.md`.
