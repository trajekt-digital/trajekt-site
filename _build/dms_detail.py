"""System-specific detail for each dealer-system page (20 Dec 2026 technical review).

The audit found the 14 system pages shared 56 to 58% of their wording. This adds what is only true of one
system: where its stock can already go, the UK data it carries that matters for a vehicle feed, and the pages
it was checked against. Facts come from _build/data/dms-facts.json (researched December 2026, sources there).
"""
import html
import json
from pathlib import Path

E = html.escape
_SRC = {s["slug"] + "-vehicle-feed.html": s for s in
        json.loads((Path(__file__).parent / "data" / "dms-facts.json").read_text())["systems"]}

# path: (short name, where stock goes [(destination, how)], what it means for the feed [(point, why it matters)])
DETAIL = {
"motordesk-vehicle-feed.html": ("MotorDesk", [
  ("AutoTrader", "AutoTrader Connect partner; updates sent by API as they happen"),
  ("eBay, Gumtree and Motors.co.uk", "Through Cazoo, formerly eBay Motors Group"),
  ("CarGurus, AA Cars, Car & Classic, carwow", "Sales channels switched on inside MotorDesk"),
  ("Google Vehicle Ads", "A feed URL you add in Merchant Center under Add products from a file"),
  ("Facebook and Instagram", "The Facebook Auto channel gives a feed URL for a Meta vehicles catalogue"),
  ("TikTok", "TikTok Auto Inventory channel"),
  ("Anywhere else", "A custom XML feed, a WordPress plugin, or the REST API with webhooks on the Growth plan and above")],
 [("Refresh times differ by channel", "MotorDesk says AutoTrader updates are instant, while other channels run on their own schedules, from every 30 minutes to daily. A price cut can be live on AutoTrader hours before it reaches Google."),
  ("The store code has to match", "MotorDesk's own guide asks you to set a matching Google shop code in the sales channel. If it does not match your Business Profile, vehicles are rejected."),
  ("Registration lookup fills the basics", "MotorDesk looks vehicles up by registration in the UK and Ireland. A lookup identifies the car; it does not write a good ad title, order the photos or describe condition, which is the work left for the feed.")]),
"vehiso-vehicle-feed.html": ("Vehiso", [
  ("Auto Trader", "Official Auto Trader Connect partner; stock is pushed and kept in sync"),
  ("CarGurus, PistonHeads, Motors.co.uk, eBay Motors, Cazoo, Gumtree", "Stock sync from Vehiso"),
  ("AA Cars", "A daily file of the vehicles you select"),
  ("Google vehicle ads", "A feed URL for Merchant Center to fetch on a schedule"),
  ("Facebook and Instagram ads", "A Meta vehicle catalogue feed URL"),
  ("Organic social posts", "Vehicles posted to Facebook, Instagram and TikTok"),
  ("Other systems", "JSON REST API and signed webhooks for stock, enquiries and sales")],
 [("Two kinds of Facebook output", "Organic posts and the Meta catalogue feed are separate. Only the catalogue feed can power Automotive Inventory Ads."),
  ("MOT due date is in the record", "Vehiso's registration lookup fills vehicle details including MOT due date, which is useful for used-car descriptions."),
  ("Free tier has a stock limit", "Vehiso's free plan covers up to 5 vehicles, so check which plan your stock level and feeds need before planning ads.")]),
"autopromotor-vehicle-feed.html": ("Autopromotor", [
  ("eBay Motors", "Feed with upload and failure reports"),
  ("Auto Trader", "A Profile Only feed was described in 2019: vehicles show on your Auto Trader profile, not in search results"),
  ("BuyaCar", "Named as a feed partner in 2019"),
  ("Spidersnet dealer website", "Stock and enquiries stay in sync"),
  ("Google Vehicle Ads", "Generated from Autopromotor stock as part of Spidersnet's managed service"),
  ("Facebook and Instagram posts", "Posted from inside Autopromotor with Autopromotor Social")],
 [("A Marketplace feed is not a catalogue", "Spidersnet announced a Facebook Marketplace stock feed in 2019. Marketplace listings and Automotive Inventory Ads are different products, and the ads need a vehicle catalogue."),
  ("Failure reports are worth reading", "The eBay Motors feed comes with upload and failure reports. A vehicle that fails there for missing data deserves a check before it goes to Google or Meta."),
  ("Motorhome stock needs its own rules", "Spidersnet's support pages mention motorhome stock. Leisure vehicles need a different body type and category from cars.")]),
"cardealer5-vehicle-feed.html": ("Car Dealer 5", [
  ("Stock in from Auto Trader", "Through Auto Trader Connect or Dealer Portal; the vendor says 1,049 dealers update this way"),
  ("Stock in from DealerKit and MotorDesk", "Supported feeds into your Car Dealer 5 website"),
  ("AutoTrader, eBay Motors, AA Cars, CarGurus, PistonHeads, Motors.co.uk", "Named advertising platforms"),
  ("Exchange and Mart, Gumtree, cinch, RAC Cars, AutoVillage", "Also named on the vendor's homepage"),
  ("Google Vehicle Ads", "Through its partner Auto.Social")],
 [("Find out where stock starts", "The vendor says over a thousand of its dealers fill their site from Auto Trader. If yours is one, make corrections at the source or in the feed, because the website copy is refreshed from the import."),
  ("Margin VAT stays in the invoice", "The DMS-5 module reports margin VAT per vehicle. The advertised price in the feed is the full price the buyer pays, not the margin figure."),
  ("The website is the landing page", "Google compares the feed with the vehicle page, so price and mileage must read the same on your Car Dealer 5 site.")]),
"clickdms-vehicle-feed.html": ("ClickDMS", [
  ("Auto Trader, eBay Motors, CarGurus", "Click Dealer describes updating once and feeding each of them"),
  ("Click Dealer website", "Connected to the same stock record"),
  ("Sage and Xero", "Accounting integrations; HMRC recognised for Making Tax Digital"),
  ("Google Vehicle Ads", "Sold by Click Dealer as a separate managed product"),
  ("Motors, PistonHeads, AA Cars, UsedCars NI", "Shown as partner logos, without feed detail")],
 [("One stock record helps", "Because the website and the portals share a record, a vehicle sold in ClickDMS should leave every channel together. The ad feed should follow the same record, not a copy."),
  ("Lookups cover the specification", "Click Dealer says lookups and automated spec population are built in. Titles and image order still need work before the stock makes good ads."),
  ("Finance wording needs care", "ClickDMS shows Codeweavers and iVendi as finance partners. Monthly figures in adverts bring FCA rules with them, so we keep the cash price as the feed price.")]),
"dealerkit-vehicle-feed.html": ("DealerKit", [
  ("Auto Trader, CarGurus, Motors, eBay", "Shown as partners on the DealerKit site"),
  ("Car Dealer 5 websites", "Car Dealer 5 lists the DealerKit feed as supported"),
  ("Xero and Sage", "Accounting partners"),
  ("Google or Meta vehicle ads", "No published feed found")],
 [("The website feed is the natural source", "If your site runs on Car Dealer 5, the stock feed DealerKit already sends it can also supply Google and Meta, with no second export."),
  ("Workshop status is not sale status", "DealerKit covers workshop and bodyshop as well as sales. A vehicle still in preparation should stay out of ads until it has photos and a price."),
  ("Vehicle data may already be there", "CAP HPI appears as a partner. Where derivative and specification data is in the record, we use it to write fuller titles.")]),
"dragondms-vehicle-feed.html": ("DragonDMS", [
  ("Auto Trader", "Auto Trader Connect, updated in real time, with leads fed back into DragonDMS"),
  ("AA Cars, CarGurus, carwow, PistonHeads", "Listed in the DragonDMS advertiser setup guide"),
  ("eBay Motors, Car Finance 247, Exchange & Mart, Used Cars NI", "Also in the advertiser setup guide"),
  ("Dragon2000 website", "Fed from the same stock book"),
  ("Google Vehicle Ads", "Offered for websites that Dragon2000 built"),
  ("Sage", "Accounts integration with a Making Tax Digital package")],
 [("Valuation data is not the advert price", "DragonDMS can hold CAP and Glass valuations next to the selling price. Only the selling price belongs in the feed."),
  ("Rich specification data", "CAP NVD and MotorSpecs add-ons hold trim and option detail. Where you have them, they make better ad titles than make and model alone."),
  ("Mixed stock is common", "The vendor lists van, classic, motorhome and motorcycle dealers as customers. Each type needs the right body type, or leaving out of car campaigns.")]),
"gemini-evolution-vehicle-feed.html": ("Gemini Evolution", [
  ("Auto Trader, Autoweb, CarGurus", "Portal integrations named by Gemini"),
  ("Dealer Internet and DealerWeb", "Dealer website integrations"),
  ("Open API", "Gemini cites more than 35 API partners"),
  ("Manufacturers", "Over 100 interfaces, including Ford, Honda, Fiat, Jaguar, Citroen and BYD"),
  ("Sage, Xero or Gemini's own accounts", "Accounting options")],
 [("New and used stock sit together", "Evolution serves franchised groups as well as independents. New, demonstrator and used vehicles need the right condition value so they do not compete in one campaign."),
  ("One group, many forecourts", "Multi-site groups need each vehicle tied to the branch where it stands. We map Evolution's branch to the Google store code."),
  ("History checks help descriptions", "CAP HPI and MotorCheck integrations mean provenance is often known. We only state it in an advert when the record confirms it.")]),
"keyloop-vehicle-feed.html": ("Keyloop", [
  ("Autotrader", "Integrated through Vehicle Hub"),
  ("Your ecommerce site", "Vehicle Hub pushes tagged sets of vehicles to it"),
  ("Other marketplaces", "Vehicle Hub keeps them in sync; Keyloop does not name them publicly"),
  ("Approved partners", "Open APIs connect DMS data to manufacturer and partner applications")],
 [("Reserved cars stay advertised", "Keyloop's UK product notes say adverts can stay live on Autotrader during negotiation or reservation until the vehicle is sold. For paid clicks you may want the opposite, so we agree a rule for reserved stock."),
  ("Tags can drive campaigns", "Vehicle Hub already groups vehicles with tags. The same tags can become campaign labels in Google and Meta."),
  ("API access is a partner route", "Keyloop's open APIs run through an approved partner programme. The website or Vehicle Hub output is often the quicker source, and we use whichever your group can release.")]),
"mydealershipview-vehicle-feed.html": ("MyDealershipView", [
  ("AutoTrader", "Authorised partner, using AutoTrader Connect for stock, adverts, valuations and Deal Builder"),
  ("CarGurus and PistonHeads", "Adverts, with CarGurus leads coming back in"),
  ("Motors, AA Cars, CarsLinkAI, MotifyMe", "Listed advertising channels"),
  ("MYDV listing pages", "A free public page for every vehicle"),
  ("Social posts", "Facebook, Instagram, X, YouTube Shorts and TikTok, as a paid add-on"),
  ("Data export", "Available on request")],
 [("Use your own site as the landing page", "MYDV gives each vehicle a free public page. Google expects the ad to land on a page for that vehicle on your own verified domain, so dealers without a website need that first."),
  ("Margin scheme invoices are separate", "MyDealershipView handles VAT margin scheme invoicing. The feed carries the full advertised price only."),
  ("MOT history is a selling point", "DVLA data and DVSA MOT history sit on the vehicle record. Long MOT and recent tests make strong description lines.")]),
"reynolds-power-vehicle-feed.html": ("Reynolds POWER", [
  ("Autotrader", "Listed as an advertising partner"),
  ("ATG and AutoWeb Design", "Dealer website and digital retailing partners"),
  ("CitNOW", "Video partner"),
  ("TrackBack and Qube", "Stock tracking and data integration partners"),
  ("Ford and DAF", "Ford Certified Provider; DAF Trucks Gold Integration Level"),
  ("Solera CAP HPI, Experian, Codeweavers", "Vehicle data and finance partners")],
 [("Trucks and vans need separating", "POWER serves commercial vehicle operators as well as car dealers. Google limits vehicle ads to non-commercial passenger vehicles and excludes anything needing a commercial licence, so that stock has to be filtered out first."),
  ("Motorcycles go to Meta, not Google", "Reynolds lists motorcycle retailers as customers. Google's vehicle ads exclude motorbikes, while Meta's catalogue supports them."),
  ("Video links can carry across", "If CitNOW films your used cars, the video can sit on the vehicle page that the ad lands on.")]),
"tekion-vehicle-feed.html": ("Tekion", [
  ("Third-party applications", "Automotive Partner Cloud is Tekion's integration route; UK partners are not listed"),
  ("Dealer website", "The usual route for UK stock to reach the web"),
  ("Auto Trader", "The other common source for UK stock"),
  ("Google or Meta vehicle ads", "No published UK feed found")],
 [("Announced UK groups are franchised", "Hartwell, with 11 locations, and Haynes Automotive are the two UK groups Tekion has announced. Franchised groups need new and used stock split, and each vehicle tied to its site."),
  ("A system change is a feed risk", "When a group moves DMS, stock IDs can change. Google treats a new ID as a new item, so we keep IDs steady through the switch."),
  ("Brands sit side by side", "The announced groups sell Ford, BYD, Omoda, Jaecoo, GWM, Changan and Vauxhall between them. Labels by brand keep manufacturer-funded budgets apart.")]),
"titan-dms-vehicle-feed.html": ("Titan DMS", [
  ("Open API", "The vendor says over 150 endpoints"),
  ("Integration partners", "The vendor claims over 80 and lists 34, mostly Australian, such as Carsales and Drive"),
  ("Power BI", "Reporting, not advertising"),
  ("UK portals", "None listed; Titan notes that access to partners varies by region")],
 [("Plant and cars in one system", "Titan's UK testimonials come from car, agricultural and construction equipment dealers. Google's vehicle ads exclude farm vehicles, so machinery has to be filtered out and advertised another way."),
  ("Check the units and the currency", "Titan is Australian and sells in several countries. UK feeds need mileage in miles and prices in pounds, so we check both on the first file."),
  ("Reports can act as a source", "If API access is not switched on for you, a scheduled stock report is enough to start.")]),
"incadea-vehicle-feed.html": ("incadea", [
  ("Manufacturers", "Integrations with more than 60 OEM brands"),
  ("Open CRM Interface", "Data exchange with outside CRM systems"),
  ("Open Accounting Interface", "Exports DMS data to accounting software"),
  ("Audatex, SilverDAT and PartsLink24", "Damage calculation and parts ordering"),
  ("UK advertising channels", "None published")],
 [("It is built on Microsoft", "incadea runs on Microsoft Dynamics 365 Business Central. Ask whoever supports your installation for a scheduled export of retail stock, which is all a feed needs to start."),
  ("Codes need plain English", "If colour, fuel or body type come out of the system as codes, Google and Meta cannot read them. We keep a mapping table that turns each code into the word the channel accepts."),
  ("Importer data is not dealer data", "incadea serves importers as well as retailers. The feed must carry only vehicles at a UK forecourt, with that forecourt's store code.")]),
}


def section(path):
    if path not in DETAIL:
        return ""
    name, outs, points = DETAIL[path]
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td></tr>' for a, b in outs)
    cards = "".join(f'<div class="x-card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in points)
    srcs = _SRC[path]["sources"]
    links = ", ".join(f'<a href="{E(u)}" target="_blank" rel="noopener nofollow">{E(u.split("/")[2].removeprefix("www."))}</a>'
                      for u in {u.split("/")[2]: u for u in srcs}.values())
    return (f'<section class="section x-dms-more"><div class="container"><p class="section-label">Stock routes</p>'
            f'<h2 class="section-title">Where {E(name)} stock can go today</h2>'
            f'<div class="x-tablewrap"><table class="x-table"><thead><tr><th scope="col">Destination</th><th scope="col">How it gets there</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2 class="section-title x-dms-h2">What to watch in a {E(name)} vehicle feed</h2><div class="x-grid3">{cards}</div>'
            f'<p class="x-dms-src">Checked against {links}, December 2026.</p></div></section>\n')
