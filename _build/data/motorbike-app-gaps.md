# Trajekt app: what motorbike dealer feeds would need

A list only. No app code was changed. Written 15 December 2026, from a read of the live app code
(`trajekt-deploy`, `origin/main` at `832d82b`) against the channel research in
`_build/data/motorbike-research.md`.

Today the app outputs Google Vehicle ads XML (`google_vehicles`) and a Meta vehicle CSV (`meta_vehicles`). It
picks `google_product_category` 916 / 920 / 4243 by vehicle type (`defaultVehicleCategory()` in
`public/shared/converters/google-vehicles.js`). The browser preview imports the same shared converters
(`public/index.html` imports `/shared/converters/*.js`), so a converter fix covers server output and preview
together. Golden and parity tests still need updating with any change.

The channel position that drives this list:
- **Meta**: bikes supported (`vehicle_type` = `motorcycle`; `body_style` must be `OTHER`).
- **Google Vehicle ads and Google Shopping**: bikes excluded. Parts, helmets and clothing are fine in Shopping.
- **Microsoft automotive ads**: the feed spec has a `motorcycle` vehicle type. The app has no Microsoft automotive output.

## Must have (bike feeds are wrong or impossible without these)

1. **Meta: add a `vehicle_type` column.** `meta-vehicles.js` `HEADERS` has no `vehicle_type`, and
   `generateCsv` writes only `HEADERS`. Every vehicle therefore goes out with no type, and Meta reads that as
   `car_truck`. A bike can't be marked as a motorcycle today, even by a rule.
   - Add the column and pass a source value through.
   - Derive the type when the source has none: motorcycle, motorbike, scooter or moped become `motorcycle`;
     quad or ATV become `powersport`; motorhome or campervan become `rv_camper`; caravan or trailer become `trailer`.
   - Normalise to Meta's enum: `car_truck`, `boat`, `commercial`, `motorcycle`, `powersport`, `rv_camper`, `trailer`, `other`.
   - **Side finding:** existing caravan and motorhome Meta feeds are affected now. They also go out typed as
     `car_truck`. Worth fixing for leisure clients whether or not bikes go ahead. Per the standing rule, this
     must be a fix for all feeds, and any client feed should be planned before its output changes.
2. **Meta: force `body_style` = `OTHER` for motorcycles.** `metaBodyStyle()` pattern-matches car words, and
   real bike body-type strings trip it:
   - "Sport Touring" or "Adventure Touring" match `touring` and become `WAGON`.
   - "Off-road", e.g. enduro, becomes `SUV`.
   - "Roadster", a common naked-bike label, becomes `CONVERTIBLE`.

   When the vehicle type is `motorcycle` or `powersport`, the body style should be `OTHER` whatever the source says.
3. **Meta: add `custom_label_0` to `custom_label_4` to the CSV columns.**
   - Neither `HEADERS` nor the output normaliser field list (`output-normaliser.js` line 86 uses
     `META_VEHICLE_HEADERS`) includes custom labels for `meta_vehicles`. So a rule that sets a custom label is
     dropped from the Meta vehicle file.
   - `google_vehicles` does include them (line 64).
   - Licence-category labels (A1 / A2 / A) are the main bike use case, and they work for cars too (price bands,
     body groups).
4. **Google Vehicle ads: stop sending motorbikes as cars.** `defaultVehicleCategory()` returns `916` (Cars,
   Trucks & Vans) for anything that isn't a motorhome or caravan. A bike in a `google_vehicles` feed is
   therefore labelled a car and sent to a programme that excludes motorcycles.
   - Detect motorcycles from the same signals (`vehicle_type`, `product_type`, title, body style, link).
   - Then at minimum show a clear warning, "Motorcycles aren't eligible for Google Vehicle ads".
   - Whether to also leave them out of the file is a product decision for Gav. The converters are deliberately
     non-destructive today ("every item is included").
5. **Google Shopping: warn when motor vehicles are in a products feed.** A dealer exporting one file of bikes
   and kit will put bikes into the Shopping feed, where they're unsupported content.
   - Flag rows with category `919` (Motorcycles & Scooters) or `916` / `920` / `503031`.
   - Also flag rows whose `product_type` or title says motorcycle or scooter *and* which have a mileage, VIN or
     registration.
   - The same check belongs in the public feed checker (`api/feed-check.js`, Google channel).

## Should have (makes bike feeds good, not just valid)

6. **Microsoft automotive ads output format.** No `microsoft_vehicles` (or similar) format exists
   (`OUTPUT_FORMATS` in `output-normaliser.js`). It's the only search-engine, feed-based route for bike stock.
   - Microsoft's spec (help.ads.microsoft.com, article 60112) requires Country, Final URL, Image URLs, Make,
     Model, Price, Target campaign, Target ad group, Title, Vehicle ID and Vehicle type. Vehicle type is required
     for anything that isn't a car.
   - Allowed vehicle types: `boat`, `car_truck`, `commercial_trailer`, `commercial_truck`, `commercial_van`,
     `motorcycle`, `powersports`, `rv_camper`. Note `powersports` is plural here; Meta uses `powersport`.
   - It would also serve car and leisure dealers. The site already has a `/microsoft-vehicle-ads` page selling
     this channel.
7. **Feed-level dealership location for Meta.** Meta requires `address` plus `latitude` and `longitude` on every
   vehicle.
   - The converter takes them only from source fields (`p.latitude`, `p.longitude`, `p.dealership_address`).
     Most single-site bike dealers' exports won't carry coordinates.
   - Add feed settings for the dealership address and coordinates that fill every row, with a per-row override
     for groups.
   - Meta errors if both address formats are sent (full address *and* city/region/country). The settings
     should write one format only.
8. **Licence-category helper.** Gov.uk categories: A1 = up to 125cc and 11 kW; A2 = up to 35 kW (and 0.2 kW/kg);
   A = unrestricted.
   - Provide a rule recipe or preset that reads engine size and power fields and writes `custom_label_0`.
   - It needs source fields such as `engine_size` / `cc` / `power_kw` to reach the rules. The Meta converter
     spreads `...p`, so source fields are available to rules. Confirm the Google vehicles path keeps them via
     `_source` too, per the rules and source-fields contract.
9. **Split one stock export into two feeds.** Bike rows go to `meta_vehicles` (and Microsoft); kit rows go to
   `google` / `meta` products. The building blocks exist ("base this feed on an existing feed", `filter_in` /
   `delete` rules). Missing: a documented recipe or wizard preset for a motorbike dealer, so it isn't hand-built
   each time.
10. **Field help and audit for bikes.**
    - The `meta_vehicles` field help (`public/js/03-feed-detail.js` around line 1867) has no `vehicle_type`
      entry, and its examples are caravans.
    - `api/lib/feed-audit.js` line 82 checks `meta_vehicles` for `condition` and `image_url` but not
      `body_style`, `mileage.value`, `mileage.unit`, `exterior_color`, `state_of_vehicle`, `address`,
      `latitude` or `longitude`, which Meta's reference marks required.
    - Add `vehicle_type`, motorcycle examples and the missing required fields.

## Check before building (unverified, could be wrong today)

11. **`engine` and `doors` in the Meta CSV.** The app writes both columns, but neither appears in Meta's
    automotive inventory ads feed reference as read on 15 Dec 2026. Confirm whether Commerce Manager accepts
    them or flags them as unrecognised. If unrecognised, they should be dropped. Engine size for bikes would
    then live in the title or trim and a custom label.
12. **`transmission` = `Other`.** `metaTransmission()` returns `Other` for anything that isn't clearly automatic
    or manual. Examples are a Honda "DCT", "Semi-auto" (currently matched to Automatic) and "CVT scooter".
    Meta's feed reference lists only `Automatic` and `Manual`. Check whether `Other` is rejected. If it is, map
    DCT and CVT to `Automatic`, and leave the field blank when unknown.
13. **Bike DMS export shapes.** Make and model are parsed from a car or caravan `product_type` layout
    ("Used > Caravans > Make > Model"). Before selling this, get a sample export from a bike-capable UK DMS
    (MotorDesk and Vehiso list motorbike dealers) and run it through both converters.

## Not needed

- No change to Google Vehicle ads categories for bikes. There is no eligible category to add, because
  motorcycles are excluded from the programme whatever `google_product_category` is set.
  (`919` = Motorcycles & Scooters, and `3931` = Golf Buggies, not motorcycles.)
- Parts and gear feeds need nothing new. They're ordinary `google` / `meta` product feeds. Correct categories
  come from the existing auto-GPC and category finder.
