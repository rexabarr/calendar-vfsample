# Harris County Residential Property Tax Protest System

Working notes for building a system that finds over-assessed Harris County homes, builds the evidence to protest them, and turns the results into leads. All numbers are 2026 tax year, single-family homes (HCAD state class `A1`), computed from HCAD's public data files unless marked otherwise.

## 1. Why this exists

- Dr. Siddiqi (Siddiqi & Associates, licensed consultant, former HCAD ARB member) passed on residential: margins are too slim, he focuses on commercial.
- The data says residential is big and mostly routine: about 70% of agent-filed home protests end in a "topline" settlement with no hearing (section 4). With software doing the evidence work, a low-fee, high-volume residential business is viable (the Ownwell model).

## 2. The market (2026, single-family homes)

| Segment | Homes | What it means |
|---|---|---|
| **All single-family homes (TAM)** | **1,157,624** | Every home could protest. |
| Protested in 2026 | 424,856 (37%) | |
| ...through an agent | ~347,000 (81% of protests) | Competitors' customers. Winnable on price and service. |
| ...by the owner | ~82,700 (19%) | Want a lower bill, did it themselves. Good leads. |
| ...by the owner, **no-show** | **12,202** | Warmest leads: filed, then never showed up. 8,645 live at the home. |
| ...by the owner, **showed up and lost** | **6,219** | Next warmest. 4,824 live at the home. |
| **Never protested** | **732,768** | Biggest pool, coldest. The comp program decides which of these are over-assessed and worth contacting. |

Win rates and value cuts:

| Filed by | Got a reduction | Median value cut |
|---|---|---|
| Agent | 84% | ~$21,000 |
| Owner | 77% | ~$20,000 |

Countywide, all property types: ~586,000 real-property protests (489,488 agent, 96,286 owner).

## 3. Economics

Real tax savings on winning home protests, using each home's actual 2026 tax districts and rates (median combined rate **2.27%**):

| Filed by | Wins | Median tax saved/yr | Average saved/yr | Median fee at 20% | at 25% |
|---|---|---|---|---|---|
| Agent | 285,459 | $482 | $721 | $96 | $121 |
| Owner | 60,390 | $463 | $663 | $93 | $116 |

- **Expected fee per signed client at 20%:** 84% win rate × $721 average saving × 20% ≈ **$121/yr**. Losses pay nothing.
- **TAM in fees at 20%:** 1.16M homes × ~$121 ≈ **$140M/yr** if every home protested; the ~347K agent-filed protests alone ≈ $42M/yr.
- Clients renew: the agent appointment form (50-162) stays on file, so a signed client can pay again every year.

### Competitors (residential benchmarks, from Rex's research)

| Firm | Fee | Notes |
|---|---|---|
| O'Connor (largest) | 50% of estimated savings | Drops to 25% for later years |
| Texas Protax | 40% of actual savings | $50 minimum per parcel; can bill $2.50 per $1,000 of value cut even with no tax savings |
| Ownwell | 25% of savings | No upfront fee. Claims 88% win rate, $774 average savings (2025, net of fee) |
| Kin | 10% of first-year savings | Invite-only |
| AppealDesk | $49 flat | DIY evidence packet; owner files |

Texas contingency fees usually run 25–50%. Under ~25% is competitive.

## 4. How protests actually end (2026, single-family)

| Result | Agent-filed | Owner-filed |
|---|---|---|
| Topline settlement (TC) | **253,801 (~70%)** | 0 |
| Formal hearing (FC changed / FN not changed) | 40,813 / 10,425 | 10,011 / — |
| Informal meeting (IC) | 17,856 | 15,501 |
| Express informal (EC) | 13,413 | — |
| iSettle online offer (EH, EO, AH, AO) | — | ~40,000 |
| No-show, no change (NN) | 10,115 | 13,063 |

"Topline" only appears for agents. It looks like a bulk settlement track between HCAD and agent firms. **Open question:** confirm with a licensed agent how topline works and what it takes to qualify.

## 5. Legal and process facts

- **Deadline:** May 15, or 30 days after the notice is mailed, whichever is later. HCAD mails notices around April.
- **Evidence from HCAD:** Tax Code §41.461 says the district must give the owner or agent its hearing evidence on request, at least 14 days before the hearing. §41.67(d) bars evidence that wasn't delivered in time. In Harris County it appears in the owner portal (owners.hcad.org > Documents) once a settlement offer is sent or an informal meeting is scheduled. It only exists after a protest is filed.
- **Grounds:** market value (needs sale prices) and unequal appraisal (§41.43(b)(3)): the value is above the median of a "reasonable number of comparable properties, appropriately adjusted." "At least 5 comps" is common practice, not law.
- **Filing evidence:** owners and agents upload evidence through iFile (owners.hcad.org).
- **Licensing:** charging to do property tax consulting requires TDLR registration (Occupations Code ch. 1152): pass the exam (70%+), $25 application + $25 registration. **Exemption (§1152.002(a)(8)):** a licensed Texas real estate broker or salesperson, or a licensed appraiser, who consults only on single-family homes, farms or ranches does not need to register. Attorneys and CPAs are also exempt. The exemption belongs to the licensed person: whether unlicensed staff can do the work under a realtor's exemption is **unconfirmed**. TDLR says brokers, salespersons and appraisers can't sponsor or hire registered consultants unless they are Senior Property Tax Consultants, and a registrant can't let an employee or associate consult without registering (16 TAC §66.70). Safest routes: register yourself (exam, $25 + $25 fees), or have the licensed person (realtor, attorney, CPA or registered consultant) be the agent of record and do or supervise the work. Consultants may not solicit by promising a specific outcome. **Open question:** whether selling DIY evidence packets counts as consulting. Ask TDLR.
- **Timing:** January 1 is the valuation date, but new values arrive in April. In 2026, 1.10M of 1.16M home notices went out in April. Agent appointment forms (50-162) can be signed any time.
- **Sale prices:** Texas is a non-disclosure state. Prices come from the MLS (HAR). Bulk MLS use in a product needs a data license from HAR. **Open question:** ask HAR's data department. Fallback: realtor partners pull comps per client.
- **Not modeled yet:** homestead 10% cap, over-65/disabled tax freezes.

## 6. Data sources

HCAD PDATA: https://hcad.org/hcad-online-services/pdata/ > Download Property Data > pick year. Direct links (2026):

| Zip | URL | Key files |
|---|---|---|
| Real Property Data | https://download.hcad.org/data/CAMA/2026/Real_acct_owner.zip | `real_acct.txt`, `deeds.txt`, `permits.txt`, `owners.txt`, `real_neighborhood_code.txt` |
| Building Information | https://download.hcad.org/data/CAMA/2026/Real_building_land.zip | `building_res.txt`, `fixtures.txt`, `extra_features*.txt`, `land.txt`, `structural_elem1.txt`, `exterior.txt` |
| Hearings Data | https://download.hcad.org/data/CAMA/2026/Hearing_files.zip | `arb_hearings_real.txt`, `arb_protest_real.txt` |
| Jurisdiction Information | https://download.hcad.org/data/CAMA/2026/Real_jur_exempt.zip | `jur_value.txt`, `jur_tax_dist_exempt_value_rate.txt`, `jur_exempt.txt` |
| Code Descriptions | https://download.hcad.org/data/CAMA/2026/Code_description_real.zip | `desc_r_*.txt` (state class, quality, extra features, neighborhood adjustments, conclusion codes) |
| Ownership history (optional) | https://download.hcad.org/data/CAMA/2026/Real_acct_ownership_history.zip | `ownership_history.txt` |

Codebook: https://hcad.org/assets/uploads/pdf/pdataCodebook.pdf

### File format gotchas

- Tab-delimited, header row, `latin-1` encoding. Read with `csv` using `delimiter="\t"` and `quoting=csv.QUOTE_NONE`.
- Join everything on `acct`. Values are padded with spaces: always `.strip()`.
- Numbers are stored as text.
- Single-family homes: `real_acct.state_class == "A1"`.
- Several files have many rows per account (fixtures, extra features, jurisdictions, structural elements).
- Some files are current year only (`extra_features_detail1/2`, ownership history).
- Agent IDs are hidden: `Agent_Code` / `protested_by` only say "Agent" or "Owner", so you can't count protests per firm.
- `deeds.txt` has the sale **date** (`dos`), never the price.
- Files are big (Real_acct_owner unzips to ~1.3 GB, Real_building_land to ~2.3 GB). Stream from the zip instead of extracting.

### Columns the system uses

| Need | File: columns |
|---|---|
| Values | `real_acct`: `tot_appr_val`, `tot_mkt_val`, `land_val`, `bld_val`, `x_features_val`, `prior_tot_appr_val`, `protested` |
| Location / grouping | `real_acct`: `Neighborhood_Code`, `Neighborhood_Grp`, `Market_Area_1`, `school_dist`, `site_addr_1..3` |
| Mailing (leads) | `real_acct`: `mailto`, `mail_addr_1/2`, `mail_city`, `mail_state`, `mail_zip`, `undeliverable` |
| Size / age / quality | `building_res`: `im_sq_ft`, `heat_ar`, `date_erected`, `eff`, `yr_remodel`, `qa_cd` (A Excellent, B Good, C Average, D Low, E Very Low, F Poor, X Superior), `accrued_depr_pct`, `bld_adj`, `size_index`, `rcnld` |
| Rooms | `fixtures`: `type`, `type_dscr`, `units` (bedrooms, baths, stories, fireplaces) |
| Pool, deck, garage | `extra_features` / `extra_features_detail1`: `cd`, `dscr`, `dpr_val`, `asd_val` |
| Land | `land`: `uts`, `unit_prc`, `adj_unit_prc`, `inf_dscr`, `ovr_dscr` (e.g. "Previous Flooding & Topo"), `val` |
| Condition elements | `structural_elem1`: `type_dscr`, `category_dscr`, `adj` |
| Neighborhood adjustment | `desc_r_26_neighborhood_num_adjust`: `adj_pcent` |
| Sales (date only) | `deeds`: `dos` |
| Protest history | `arb_protest_real`: `protested_by`, `protested_dt`; `arb_hearings_real`: `Letter_Type`, `Initial_Appraised_Value`, `Final_Appraised_Value`, `Release_Date` |
| Tax rates | `jur_value`: `tax_district`, `pct_district`, `taxable_val`; `jur_tax_dist_exempt_value_rate`: `tax_dist`, `curr` (rate per $100) |

### Hearing result codes (`Letter_Type`)

| Code | Meaning |
|---|---|
| TC / TN | Topline value changed / not changed |
| FC / FN | Formal hearing value changed / not changed |
| IC / IN | Informal value changed / not changed |
| EC | Express informal value changed |
| EH / EO | iSettle electronic: HCAD offer / owner opinion accepted |
| AH / AO | iSettle appraiser: HCAD offer / owner opinion accepted |
| NN | No-show, no change |
| DC | Dismissed, parties agree on value |

Full list in `desc_r_25_conclusion_code.txt`.

## 7. The system

### Step 1: Load
Stream the zips each year: preliminary values when notices post (April), certified later. Keep only `A1` homes.

### Step 2: Find comps (equal and uniform)
For each home, candidates in the same `Neighborhood_Code` with:
- heated area within ±15%
- effective year built within ±10 years
- same quality code (`qa_cd`)
- similar land size

Widen to `Neighborhood_Grp` if there are fewer than 5.

### Step 3: Adjust
Adjust each comp's appraised value to the subject home:
- size: neighborhood $/sq ft, derived by regression (one Cypress street came out ~$71/sq ft)
- age and condition
- land value difference (use HCAD's land values directly)
- pool and other extra features (use HCAD's `dpr_val`)

### Step 4: Test
Take the 5–10 best comps. If the subject's appraised value is above the median of their adjusted values, it's a case. Reduction target = subject value − median.

### Step 5: Dollar value
Tax saved = reduction × the home's combined rate (sum of `curr`/100 over districts where `taxable_val > 0`). Fee = savings × fee %.

### Step 6: Output
- **Evidence sheet per home:** subject plus 5 comps with adjustments, ready to upload to iFile.
- **Ranked lead lists:**
  1. Owner-filed, no-show (12,202)
  2. Owner-filed, showed up and lost (6,219)
  3. Never protested, over-assessed per Step 4 (subset of 732,768)
- Every lead has the owner's name (`mailto`) and mailing address. No phone or email in HCAD data.
- Densest lead ZIPs (lists 1+2): 77433 (649), 77429 (385), 77449 (382), 77024 (364), 77373 (360), 77346 (348), 77084 (339), 77375 (332).

### Outreach costs (2026 USPS rates, effective July 12, 2026; vendor prices vary)

| Method | Cost per piece | Targeted? |
|---|---|---|
| Door hangers, self-delivered | ~$0.05–0.10 print + your time | Yes, by address (never in mailboxes) |
| EDDM postcards | ~$0.26 postage + ~$0.05–0.10 print | No: every door on a carrier route |
| Marketing Mail presort postcards | $0.395–0.467 postage + print, via a mail house with a permit | Yes, by name |
| Lob / Postalytics / Stannp | ~$0.60–1.05 all-in | Yes |
- After filing: pull HCAD's evidence from the portal and rebut it.

### Adding sale prices (market-value case)
`deeds.dos` shows which comps sold and when. Get prices for just those homes from the MLS via realtor partners. Adjust older sales to January 1 using HAR monthly stats. Watch for builder sales not on the MLS and seller concessions.

### What the owner supplies (short form)
- confirm or correct HCAD's record (sq ft, baths, pool)
- photos and repair estimates for real condition problems

### Worked example (from the "Values on Same Street" screenshot)
20306 Magnolia Flint Dr, Cypress: 2,878 sq ft, appraised $575,000. The 5 nearest-size homes on the street, adjusted for size at ~$71/sq ft, have a median of ~$608,000. The home is ~$33,000 **below** its neighbors, so there's no equal-appraisal case. The system should skip it.

## 8. Open questions

- [ ] How does "topline" settlement work, and what does an agent need to qualify?
- [ ] TDLR: does selling DIY evidence packets count as consulting?
- [ ] HAR: can MLS sold data be used in a product, and what does a data license cost?
- [ ] Get a real HCAD evidence packet to compare against our comp output.
- [ ] Model the homestead 10% cap and over-65 freezes in savings.
- [ ] Choose a business route: get licensed, partner with a licensed consultant, or sell DIY packets.

## 9. Sources

- HCAD PDATA and codebook: https://hcad.org/hcad-online-services/pdata/ and https://hcad.org/assets/uploads/pdf/pdataCodebook.pdf
- Tax Code §41.461: https://texas.public.law/statutes/tax_code_section_41.461
- Tax Code §41.67: https://codes.findlaw.com/tx/tax-code/tax-sect-41-67/
- Tax Code ch. 41 (verify current text): https://statutes.capitol.texas.gov/Docs/TX/htm/TX.41.htm
- HCAD owner portal help: https://owners.hcad.org/publicArea/help.aspx
- Competitor fees: O'Connor terms (poconnor.com), AppealDesk vs Texas Protax (appealdesk.com), Ownwell review (moneycrashers.com), Kin terms (kin.com)
