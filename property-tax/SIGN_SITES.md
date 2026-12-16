# Yard sign sites: 10 busy Harris County crossings near winnable tax cases

Built from HCAD 2026 data plus TxDOT traffic counts. Companion to `SYSTEM.md`.

## The ten sites

"Winnable homes" = single-family homes within 0.75 mile that did **not** have an agent protest in 2026 and that we estimate could save $500 or more a year in tax. "Tax at stake" = the sum of those estimated yearly savings. "Over comps" = of those homes, how many are valued 5% or more above similar nearby homes (the equal-appraisal flag from `SYSTEM.md`).

| # | Crossing (area) | Cars/day (main road / cross road) | Winnable homes | Tax at stake/yr | Over comps | Map | Private lots at the corner to ask |
|---|---|---|---|---|---|---|---|
| 1 | Kirby Dr & University Blvd (West U / Rice Village) | 31,700 / 7,700 | 1,016 | $2.1M | 178 | [map](https://www.google.com/maps?q=29.71505,-95.41842) | 2537 University Blvd (Dutch Line Properties II Ltd); 2510 University Blvd (University Northwest LLC) |
| 2 | Washington Ave & W TC Jester Blvd (Rice Military) | 19,700 / 11,500 | 2,617 | $2.2M | 322 | [map](https://www.google.com/maps?q=29.77066,-95.41745) | 5555 Washington Ave (Washington Shopping Center Ltd); 5401 Washington Ave (CVS) |
| 3 | Ella Blvd & W 43rd St (Oak Forest) | 24,400 / 12,400 | 1,452 | $1.9M | 308 | [map](https://www.google.com/maps?q=29.82827,-95.42963) | 1201 W 43rd St (Corner Forty Three LLC); 4208 Ella Blvd (Ella Blvd Retail Center LLC); 4303 Ella Blvd (Global New Millennium Partners Ltd) |
| 4 | Wilcrest Dr & Memorial Dr (Wilchester) | 25,300 / 19,700 | 823 | $1.8M | 207 | [map](https://www.google.com/maps?q=29.77261,-95.57593) | 444 N Wilcrest Dr (Wilchester Club); 13211 Memorial Dr (Memorial Dr Houston LLC) |
| 5 | San Felipe St & Bening Dr (Tanglewood / Westhaven) | 32,100 / 7,800 | 803 | $1.5M | 266 | [map](https://www.google.com/maps?q=29.75002,-95.47957) | 5775 San Felipe St (Texas SFI Partnership 19 Ltd) |
| 6 | Bingle Rd & Westview Dr (Spring Branch) | 25,200 / 6,900 | 945 | $1.7M | 150 | [map](https://www.google.com/maps?q=29.79382,-95.50047) | None found within 120 m; look for a business on the corner |
| 7 | S Post Oak Rd & Willow Bend Blvd (Willowbend / Westbury) | 50,900 / 11,500 | 660 | $0.9M | 403 | [map](https://www.google.com/maps?q=29.66428,-95.46410) | 10720 S Post Oak (Ashish Ventures LLC); 10721 S Post Oak (Panjwani Properties Ltd); 10801 S Post Oak (Allstate bank branch) |
| 8 | Airline Dr & W Cavalcade St (Heights) | 16,300 / 16,200 | 1,446 | $1.5M | 373 | [map](https://www.google.com/maps?q=29.80385,-95.38193) | 1836 Airline Dr (Riss C Store LLC); 1841 Airline Dr (Susser Petroleum); 1828 Airline Dr (Eyedeal Properties LLC) |
| 9 | Gessner Rd & Kempwood Dr (Pinecrest / Spring Shadows) | 22,700 / 14,300 | 1,217 | $1.2M | 315 | [map](https://www.google.com/maps?q=29.82270,-95.54526) | 2750 Gessner Dr (MRF Petroleum); 2740 Gessner Dr (Walmart / Murphy Oil #6737); 2808 Gessner Rd (Walgreens) |
| 10 | Fry Rd & Tuckerton Rd (Bridgeland, Cypress) | 32,400 / 9,100 | 943 | $1.0M | 80 | [map](https://www.google.com/maps?q=29.92645,-95.72819) | None found within 120 m (Bridgeland is a master-planned community; ask the commercial owners along Fry) |

Full numbers: `sign_sites.csv`.

## How the sites were chosen

1. **Screened every home.** All 1,068,497 single-family homes with enough comparable neighbors were compared with up to 10 similar homes in the same HCAD neighborhood, adjusted for size, age, land and extras. 111,372 look at least 5% over their comps with at least $500 a year in tax at stake (screened on the April notice values, not the post-protest values).
2. **Expected savings per home.** Each home gets the larger of (a) its equal-appraisal estimate and (b) a 6% value cut, which is about what nearly everyone who protested in 2026 won. Using the tax rates from each home's actual taxing districts.
3. **Placed on the map.** HCAD's parcel map gave each home a latitude and longitude.
4. **Found busy crossings.** From TxDOT's roadway inventory: 940 places in Harris County where an arterial with at least 12,000 cars a day meets another road with at least 4,000.
5. **Scored each crossing** by the tax dollars of winnable homes within 0.75 mile, times the square root of its traffic (so a very busy road helps, but doesn't swamp the homes). Picked the top 10 at least 5 km apart so catchments don't overlap.
6. **Listed private commercial and vacant-commercial lots** within 120 m of each crossing, as places to ask for permission.

## Check before you buy signs

- **Don't put signs in the public right-of-way** (the grass strip by the road, utility poles, medians). Those are illegal "bandit signs" in Texas and get removed and fined. Search results put Harris County fines at $500 to $1,000 per sign and City of Houston fines at $300 to $500, but I didn't confirm current amounts or the text of Transportation Code ch. 393. Get written or verbal permission from the owner of the private lot, and ask the county or city what's allowed.
- **HOAs** (e.g. Bridgeland, Wilchester Club) have their own sign rules.
- **The picks lean toward expensive inner-loop and west-side neighborhoods**, because bigger home values mean bigger savings. It also reflects that the weight is on dollars, not on how many homes are over their comps. If you want the sign network in one region (Cypress, Katy, Spring), rerun with that area only.
- **The over-comps flag is only a rough guide.** When I checked it against 2026 results, homes it flagged got a median 6.5% cut against 5.9% for the rest. Nearly everyone who protested won something, so the main driver here is tax dollars at stake, not who is most over-assessed.
- **Traffic counts are TxDOT's most recent count for each road segment.** Some are from 2016 and some from 2024. Roads change.
- **Crossings come from TxDOT road data.** I couldn't pull a signal map, so check each crossing for a light and a place drivers wait. Do a drive-by before committing.
- **The sign reaches everyone who drives past, not only homeowners in the catchment.** The 0.75-mile area is a proxy for who lives near enough to pass it regularly.
- **These are 2026 values.** New 2027 values arrive in April, so rerun the screen then.
- **Licensing:** see `SYSTEM.md`. A sign that promises a result may break TDLR's rules.

## Sources

- HCAD 2026 PDATA files and the parcel map (GIS): https://hcad.org/hcad-online-services/pdata/
- TxDOT Roadway Inventory 2024 (road names, traffic counts and road classes): https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/Roadway_Inventory_2024/FeatureServer
- Bandit signs: https://houstontx.gov/ips/banditsigns.html and https://www.txdot.gov/manuals/trf/smk/introduction/authority_install_signs-i1000469/illegal_traffic_control_devices-i1000539.html
