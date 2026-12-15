# Motorbike dealers: channel research (15 December 2026)

Question: can UK motorbike dealers advertise bikes through Google Vehicle ads and Meta automotive inventory
ads today?

## Verification status

- **Google help pages could not be opened today.** Every support.google.com request returned Google's
  "unusual traffic" CAPTCHA page. This happened in the research tools, the in-app browser and Chrome, all on
  the same network. Nobody tried to solve it.
- The Google policy wording below comes from Google's own search-indexed text of those pages. It is consistent
  across two separate Google pages. It also matches the research behind the live site's vehicle pages and
  blog posts (written 14 December 2026, when the pages were reachable).
- **Treat the Google policy points as "very likely, re-check by eye before publishing".**
- Everything else below was read on the official page today.

## Google

| Point | Finding | Source | Status |
|---|---|---|---|
| Vehicle ads: motorcycles | Excluded. The policy's examples of excluded vehicle types include motorcycles, motorbikes and boats. Allowed: non-commercial passenger vehicles, incl. RVs, campers and non-motorised trailers (ATVs/UTVs appear on one version). | https://support.google.com/google-ads/answer/11544533 (Vehicle ads policies) | Search-indexed text, not opened today |
| Vehicle ads: overview | Not allowed: commercial vehicles, farm vehicles, buses, two-wheelers, trains, boats. No private sellers or brokers. | https://support.google.com/merchants/answer/11189169 | Search-indexed text, not opened today |
| Vehicle ads: UK status | Open beta. Apply via the contact form once prerequisites are met, then enable under Add-ons. VIN optional in the UK; use `id`, which must appear on the landing page. Runs in Performance Max or Standard Shopping with a vehicle data source. | https://support.google.com/merchants/answer/15312145 , https://support.google.com/merchants/answer/15560833 | Search-indexed text, not opened today |
| Shopping and free listings: motorcycles | Not allowed. Motor vehicles used to transport people on public roads are unsupported, with motorcycles and mopeds as examples. The exception is vehicles sold through vehicle ads. | https://support.google.com/merchants/answer/6150006 (Unsupported Shopping content) | Search-indexed text, not opened today |
| Is any market open to motorcycles? | No evidence found that any market allows them. | n/a | Not confirmed either way |
| Product taxonomy | `919` = Vehicles & Parts > Vehicles > Land Vehicles > Motorcycles & Scooters. `3931` = Golf Buggies (NOT motorcycles). `503031` Off-Road and All-Terrain Vehicles; `3018` ATVs & UTVs. Parts and gear IDs are listed on `/motorcycle-parts-gear-feed`: 2110, 6493, 5908, 5106, 5959, 5962, 6006, 7003, 5463, 6091, 6088, 5512, 6083, 8313, 2977, 2820, 908, 2641, 2935, 3318. No motorcycle boots category exists. | https://www.google.com/basepages/producttype/taxonomy-with-ids.en-GB.txt (version 2021-09-21) | **Verified** (file downloaded; every ID checked) |

## Meta

| Point | Finding | Source | Status |
|---|---|---|---|
| Motorcycles supported | `vehicle_type` (optional): `car_truck` (default if missing), `boat`, `commercial`, `motorcycle`, `powersport`, `rv_camper`, `trailer`, `other`. Enums are case-insensitive. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/auto-ads/reference | **Verified** |
| Same enum on API and filters | API: `BOAT, CAR_TRUCK, COMMERCIAL, MOTORCYCLE, OTHER, POWERSPORT, RV_CAMPER, TRAILER`. Product sets can filter on it. | https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/product-catalog/vehicles , https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/product-catalog/product_sets | **Verified** |
| Body style for bikes | `body_style` is required. Feed values: CONVERTIBLE, COUPE, HATCHBACK, MINIVAN, TRUCK, SUV, SEDAN, VAN, WAGON, CROSSOVER, SMALL_CAR, OTHER. No motorcycle value, so bikes use `OTHER`. | Feed reference (above) | **Verified** (the "use OTHER" step is our inference) |
| Required fields | vehicle_id, title, description, url, make, model, year, mileage.value (0 for new), mileage.unit (MI or KM), image[0].url (1 to 20, 4 MB), body_style, price (amount + ISO code), exterior_color, state_of_vehicle (New/Used/CPO), address (one format only: both together errors), latitude, longitude. Conditional: fb_page_id (on-Facebook destination), dealer_privacy_policy_url (lead form). | Feed reference | **Verified** |
| Optional fields | vin (optional in the feed reference; the API page marks it required, a conflict), trim, transmission (Automatic/Manual), drivetrain, fuel_type (incl. GASOLINE, ELECTRIC), condition, availability, custom_label_0 to 4, dealer fields. **No engine size field.** | Feed reference | **Verified** |
| UK availability | No country list found on any official page, and nothing excludes the UK. Meta's own reference includes a UK sample feed (GBP, MI, United Kingdom). | Feed reference; help 1510143265745613, 143781049600895 | UK not named explicitly: **unverified**, nothing against |
| Catalogue setup | Commerce Manager: choose Auto, then Vehicles. | https://www.facebook.com/business/help/143781049600895 | **Verified** |
| Special Ad Category (UK) | Loans, including car loans, need the Financial products and services category for UK audiences. The on-Facebook destination setup page says vehicle inventory advertisers should choose it. Effects: no lookalikes, fixed age range, minimum radius (help 2220749868045706 lists UK at 10 miles; dev doc says 15 km for Europe). | https://www.facebook.com/business/help/1157846251802527 , https://www.facebook.com/business/help/230418171375635 , https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category | **Verified** (radius figures conflict between pages) |
| Marketplace dealer listings | Partner-feed listings pages now 404. Dealers reach Marketplace via ads placements. | help 346345493170863, 257096552614729 | UK status of partner listings **unverified** |

## Microsoft (checked because the site sells Microsoft vehicle ads)

| Point | Finding | Source | Status |
|---|---|---|---|
| Motorcycles | Vehicle type values: `boat`, `car_truck`, `commercial_trailer`, `commercial_truck`, `commercial_van`, `motorcycle`, `powersports`, `rv_camper`. Required for anything that isn't a car. | https://help.ads.microsoft.com/#apex/ads/en/60112/-1 | **Verified** |
| UK | "Available globally in English". The UK is not named. Runs in Search campaigns, not Shopping. | https://help.ads.microsoft.com/#apex/ads/en/60103/-1 | **Verified** wording; UK by implication |

## UK licence categories (used for licence labels)

A1: up to 125cc, 11 kW and 0.1 kW/kg, age 17. A2: up to 35 kW and 0.2 kW/kg, age 19. A: unrestricted, age 24
direct or 21 progressive. CBT allows up to 125cc and 11 kW on L plates from 17. Sources:
https://www.gov.uk/ride-motorcycle-moped/bike-categories-ages-and-licence-requirements and
https://www.gov.uk/motorcycle-cbt (**Verified**).

## Before publishing

1. Open 11544533, 11189169 and 6150006 in a normal browser on another network and confirm the motorcycle
   exclusion wording is still current.
2. Decide whether to keep the hub's nav and footer link (added on this branch, site-wide).
