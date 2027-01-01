"""Wave 1 of the 50-page SEO plan: bill-went-up pages, /save pages, guides, fee pillar and three new fee explainers.
Every page: named author, sources, checked date. Facts checked November 24, 2026. Where a source is a news report
rather than the provider, the page says "reported"."""
import html
import ui, author
import build_bills as BB
import build_extra as BE
import billrep_ui as BR

esc = lambda s: html.escape(str(s), quote=True)
SITE = "https://yourbillcheck.com"
CHECKED = "November 24, 2026"
DATE = "2026-11-24"
TEL = BE.PHONE_TEL
TXT = BE.PHONE_TXT

# ---------------------------------------------------------------- new fee explainers (merged into build_extra.FEES)
BE.FEES["spectrum-wifi-fee"] = ("Spectrum Wi-Fi fee",
  "Spectrum includes the modem but charges a monthly fee when you use a Spectrum Wi-Fi router. Reports put the fee at $5 to $10 a month depending on the plan, and it is $0 if you use your own router.",
  "Spectrum's modem is included. If you also want Spectrum to supply the Wi-Fi router, it bills that as a Wi-Fi service fee. Some higher tiers include Advanced Wi-Fi in the plan price, while lower tiers charge for it, and Wi-Fi extenders (pods) are billed separately. If you connect your own router to Spectrum's modem, no Wi-Fi fee applies.",
  [("Standard Spectrum Wi-Fi router", "$5/mo reported (BroadbandNow)"),
   ("Advanced Wi-Fi", "$10/mo on lower tiers; included on Spectrum's Gig and 2 Gig plans (WhistleOut, 2026)"),
   ("Wi-Fi extenders (pods)", "Reported at $3 to $5/mo each depending on the date and plan"),
   ("Your own router", "No Wi-Fi fee. The modem is included.")],
  ["Check your bill for a line named Wi-Fi, Advanced Wi-Fi or Wi-Fi service.",
   "A router you own pays for itself in about 10 months at $10 a month, or about 20 months at $5 a month, against roughly $100 for a good router.",
   "Ask whether your tier includes Advanced Wi-Fi before you accept a charge for it.",
   "Remove pods you do not use. Each one adds its own monthly line."],
  [("Does Spectrum charge for a modem?", "Third-party reviews (sources below) say the modem is included and the monthly charge is for a Spectrum Wi-Fi router, reported at about $5 to $10 on some plans. If you use your own router you generally should not see that fee; confirm on your bill."),
   ("Is the Spectrum Wi-Fi fee mandatory?", "No. It applies only if you use a Spectrum-supplied Wi-Fi router. With your own router there is no Wi-Fi fee, but Spectrum support can only help with equipment it supplies."),
   ("Why did a Wi-Fi fee appear on my bill?", "Usually because the plan changed, a promotion that covered it ended, or a router or pod was added. Look at the date it first appears and call to ask what triggered it.")],
  [("BroadbandNow: Spectrum Internet deals (Wi-Fi fee and own router)", "https://broadbandnow.com/Spectrum-Internet-deals"),
   ("WhistleOut: Spectrum Internet 500 Mbps (Advanced Wi-Fi by tier)", "https://www.whistleout.com/Internet/Providers/Charter-Spectrum/Fiber/Spectrum-Internet-500Mbps")])
BE.TITLES["spectrum-wifi-fee"] = "Spectrum WiFi Fee Explained: What It Is and How to Avoid It"

BE.FEES["xfinity-data-overage"] = ("Xfinity data cap and overage charge",
  "On Xfinity plans that still have a data allowance, going over 1.2 TB costs $10 for each extra 50 GB, up to $100 a month. Newer Xfinity internet plans come with unlimited data, and an unlimited add-on is sold for older ones.",
  "Some older Xfinity plans include 1.2 TB of data a month. If you use more, Xfinity automatically adds a 50 GB block and charges $10 plus tax for each, capped at $100 a month. Xfinity says you can avoid the charges by moving to a current plan with unlimited data or adding Unlimited Data (or xFi Complete where it is sold). Reviewers report the add-on at about $30 a month, so three overage blocks in a month already cost as much as unlimited.",
  [("Xfinity (legacy data plan)", "1.2 TB allowance, then $10 per 50 GB, maximum $100/mo"),
   ("Xfinity (current plans)", "Unlimited data (reported Jan 2026)"),
   ("Xfinity Unlimited Data add-on", "About $30/mo reported"),
   ("Cox", "Historically 1,280 GB with $10 per 50 GB"),
   ("AT&T Internet", "Some plans 1,024 GB with $10 per 50 GB; unlimited on faster plans"),
   ("Spectrum, Verizon Fios, Frontier, Optimum", "No data caps")],
  ["Look at the Internet section of your bill for a usage charge, and in the Xfinity app for data usage.",
   "If this is the first time you went over in 12 months, ask about the courtesy month: Xfinity says its current policy is not to charge the first time you exceed the allowance in a 12-month period, and that policy can change.",
   "If you go over most months, compare three or more $10 blocks against the unlimited add-on or a current plan.",
   "Ask for a move to a current unlimited plan rather than paying for the add-on. It may cost the same or less."],
  [("Does Xfinity still have data caps?", "Reports in 2026 say current Xfinity internet plans include unlimited data, but older plans can still carry a 1.2 TB allowance. Your bill shows which you have."),
   ("What is the most Xfinity can charge for data overage?", "$100 a month, according to Xfinity's own support page."),
   ("How much data is 1.2 TB?", "Roughly 400 hours of HD streaming, but 4K video, game downloads and cloud backups can use it much faster in a large household.")],
  [("Xfinity: data usage and overage charges", "https://www.xfinity.com/support/internet/data-usage-exceed-usage"),
   ("Xfinity: data usage plan", "https://www.xfinity.com/support/articles/data-usage-plan"),
   ("CableTV.com: Xfinity data cap and unlimited add-on", "https://www.cabletv.com/xfinity/internet/data-cap"),
   ("HighSpeedInternet.com: what you actually pay for Xfinity (Jan 2026)", "https://highspeedinternet.com/resources/xfinity-real-costs")])
BE.TITLES["xfinity-data-overage"] = "Xfinity Data Cap and Overage Charges Explained"

BE.FEES["verizon-administrative-charge"] = ("Verizon Administrative and Telco Recovery Charge",
  "The Administrative and Telco Recovery Charge is a monthly per-line charge on Verizon wireless bills. Verizon says it is not a tax and not required by the government, and that it can change. It does not apply to Verizon Fios home internet bills as a separate item.",
  "Verizon describes this charge as recovering certain administrative and telco costs, including regulatory and industry compliance (such as E911 and number portability), property taxes, and network facilities, operations and maintenance. It was renamed from the Administrative Charge in June 2022 and is billed on each line. Verizon's own support page says it is not a governmental tax or government-imposed fee, and its page excludes 5G Home Internet and LTE Home Internet from the latest increase. Separately, Verizon lists a Regulatory Charge that rose from $0.21 to $0.26 per voice line on November 1, 2026.",
  [("Verizon Wireless phone lines", "Billed per line; rose from $1.95 in 2022 to $3.30 by 2024, then +$0.20 on Dec 18, 2024 (reported)"),
   ("Verizon data-only devices (tablets, hotspots)", "Also billed per device"),
   ("Verizon 5G / LTE Home Internet", "Excluded from the latest increase, per Verizon"),
   ("Verizon Fios", "Fios bills carry other lines, such as the Fios TV broadcast fee; this wireless charge is not part of Fios internet"),
   ("AT&T and T-Mobile (comparison)", "AT&T Administrative and Regulatory Cost Recovery Fee; T-Mobile Regulatory Programs and Telco Recovery Fee")],
  ["Find the line on your bill and multiply it by your number of lines to see the yearly cost.",
   "When comparing plans, count the per-line charge. It is not part of the advertised price.",
   "Ask whether a plan advertised as 'taxes and fees included' covers it.",
   "Remove lines or devices you do not use; the charge is per line."],
  [("Is the Administrative and Telco Recovery Charge a tax?", "No. Verizon says it is not a governmental tax or a government-imposed fee."),
   ("Can I get it removed?", "Not as a separate item. It applies to every line, so the practical way to lower it is to cancel lines you do not use or compare carriers' all-in prices."),
   ("Is the Federal Subscriber Line and Access Recovery Charge the same thing?", "No. That line is a home phone (landline) charge. Verizon's billing glossary describes the federal subscriber line charge as an FCC-authorized surcharge billed on each local telephone line, and the federal access recovery charge as a surcharge that helps the carrier cover the costs of federal, state and local regulations. The Administrative and Telco Recovery Charge is a separate per-line charge on Verizon wireless bills. If you see a subscriber line charge but have no home phone line, ask Verizon which line it is billed on."),
   ("Did Verizon settle a lawsuit over this charge?", "Verizon agreed to a settlement of a lawsuit over how the administrative fee was disclosed and said it denied wrongdoing. It also said it will keep charging the fee and may raise it.")],
  [("Verizon: about taxes, fees and mobile surcharges", "https://www.verizon.com/support/surcharges"),
   ("Verizon: billing glossary (subscriber line and access recovery charges)", "https://www.verizon.com/support/consumer/account/understand-bill/billing-glossary"),
   ("Android Authority: Verizon administrative charge rises $0.20 per line (Dec 2024)", "https://www.androidauthority.com/verizon-admin-fee-increase-3505347"),
   ("Android Authority: Verizon settlement and continued charge", "https://www.androidauthority.com/verizon-administrative-and-telco-recovery-charge-2024-3403672")])
BE.TITLES["verizon-administrative-charge"] = "Verizon Administrative and Telco Recovery Charge Explained"

# ---------------------------------------------------------------- per-fee overrides (anti-template, 2026-11-30)
# Titles, descriptions, H1s and leads matched to the searches each page gets in Search Console (Nov 2026).
# No new facts: every figure below is already on the page and in its sources.
TRK = '<a href="/guides/internet-price-increases-2026">2026 price increase tracker</a>'

BE.TITLES["xfinity-data-overage"] = "Xfinity Data Cap Overage: $10 per 50 GB, Up to $100"
BE.DESCS["xfinity-data-overage"] = ("Over Xfinity's 1.2 TB allowance on an older plan? Each extra 50 GB costs $10, up to $100 a month. "
                                    "How to check your usage and when unlimited costs less.")
BE.H1S["xfinity-data-overage"] = "Xfinity data cap: what going over 1.2 TB costs"
BE.LEADS["xfinity-data-overage"] = "On older Xfinity plans with a 1.2 TB allowance, each extra 50 GB is billed at $10, up to $100 a month."
BE.EXTRA["xfinity-data-overage"] = ('<p>Not sure an overage is the reason your Xfinity bill changed? '
    '<a href="/bills/xfinity-bill-went-up">Why Xfinity bills go up</a> covers promo endings and rate changes, and our '
    + TRK + ' lists dated increases by provider.</p>'
    '<div class="call tip"><b>What to say when you call</b>"I see a data usage charge on my bill. Is my plan one with a 1.2 TB allowance? '
    'Can you move me to a current plan with unlimited data? What is my total monthly price, with taxes, before and after the change, '
    'and does it affect my promotion or price guarantee?"</div>'
    '<p>You may not need to switch providers or buy the add-on. If this is the first time you went over in 12 months, ask about the courtesy month; Xfinity says its current policy is not to charge it, though that can change. If you only go over now and then, '
    'one or two $10 blocks in a month cost less than the add-on, which reviewers report at about $30 a month. At three blocks the cost is about the same, and above that the add-on is cheaper. More call scripts: '
    '<a href="/save/lower-xfinity-bill">how to lower your Xfinity bill</a> and the '
    '<a href="/save/xfinity-retention-department">Xfinity retention script</a>.</p>')

BE.TITLES["verizon-administrative-charge"] = "Admin & Telco Recovery Charge on Verizon: What It Means"
BE.DESCS["verizon-administrative-charge"] = ("Verizon's Admin and Telco Recovery Charge is a per-line wireless fee, not a tax. What it covers, "
                                             "how it differs from the home phone access recovery charge.")
BE.H1S["verizon-administrative-charge"] = "Verizon's Administrative and Telco Recovery Charge: what it means"
BE.LEADS["verizon-administrative-charge"] = "A per-line charge on Verizon wireless bills. Verizon says it is not a tax or a government fee."
BE.EXTRA["verizon-administrative-charge"] = ('<p>Other carriers bill similar per-line charges under different names: see '
    '<a href="/fees/recovery-and-regulatory-fees">recovery and regulatory fees</a>. For the rest of a Verizon bill, see '
    '<a href="/bills/verizon">why a Verizon bill is high</a>; for dated price changes, our ' + TRK + '.</p>')

BE.TITLES["spectrum-wifi-fee"] = "Does Spectrum Charge for the Modem? Wi-Fi Fee Explained"
BE.DESCS["spectrum-wifi-fee"] = ("Spectrum includes the modem. The monthly charge is for its Wi-Fi router, reported at $5 to $10, "
                                 "and Gig plans include Advanced Wi-Fi. Your own router: no fee.")
BE.H1S["spectrum-wifi-fee"] = "Spectrum Wi-Fi fee: the modem is included, the router is billed"
BE.LEADS["spectrum-wifi-fee"] = "Spectrum does not bill separately for the modem. The monthly line is for its Wi-Fi router, and your own router avoids it."
BE.EXTRA["spectrum-wifi-fee"] = ('<h2>What to say when you call Spectrum</h2>'
    '<div class="call tip">"Hi, I see a Wi-Fi charge on my bill. Is it for a Spectrum Wi-Fi router I am using, or for Advanced Wi-Fi or pods? '
    'Does my plan include it? If I use my own router, can you take the charge off my account? Please tell me the new monthly total and note the call on my account."</div>'
    '<p>You may not need to change anything: if you like the Spectrum router and the fee is small, keeping it avoids buying and setting up your own. '
    'We would not switch providers over a Wi-Fi line reported at $5 to $10 a month alone; compare the full monthly total instead.</p>'
    '<p>If the Wi-Fi line is not the only change, see '
    '<a href="/bills/spectrum-bill-went-up">why Spectrum bills go up</a> and '
    '<a href="/save/lower-spectrum-bill">ways to lower a Spectrum bill</a>. Dated increases by provider are in our ' + TRK + '.</p>')

BE.TITLES["data-overage-fee"] = "Overage Fee on Your Internet Bill: Which Plans Cap Data"
BE.H1S["data-overage-fee"] = "Data overage charges on home internet: who still caps data"
BE.LEADS["data-overage-fee"] = "Many large home internet providers now list unlimited data. Where a cap remains, your broadband label must show it."
BE.EXTRA["data-overage-fee"] = ('<p>On Xfinity? The exact allowance and the $100 monthly maximum are on our '
    '<a href="/fees/xfinity-data-overage">Xfinity data cap page</a>. If your bill rose without an overage line, check our ' + TRK + '.</p>'
    '<div class="call tip"><b>What to say when you call</b>"I see an overage or extra-data charge of $[amount] on my internet bill. '
    'Which cap does my plan have, and what is my usage this month? Is there an unlimited option, and can you credit this charge?" '
    'Do not count on a credit; ask for the answer in writing or in the account notes.</div>'
    '<p>You may not need to switch: if you go over rarely, compare the provider\'s unlimited add-on price with what you pay in overages before you change plans or providers.</p>')

BE.TITLES["broadcast-tv-fee"] = "Broadcast TV Fee and Broadcast Surcharge Explained"
BE.DESCS["broadcast-tv-fee"] = ("The broadcast TV fee pays for local broadcast channels such as ABC, CBS, NBC and FOX affiliates. "
                                "It is not a tax, and it can change even during a promotion.")
BE.H1S["broadcast-tv-fee"] = "Broadcast TV fee: the charge for local channels on a cable bill"
BE.LEADS["broadcast-tv-fee"] = "A provider charge for carrying local stations, often billed outside the package price. Internet-only plans do not have it."
BE.EXTRA["broadcast-tv-fee"] = ('<p>TV bills often carry a second channel charge too: see the '
    '<a href="/fees/regional-sports-fee">regional sports fee</a>. For other reasons a bill rises, see '
    '<a href="/guides/why-internet-bill-went-up">why internet bills go up</a> and our ' + TRK + '.</p>')

# IMPROVE 2026-12-21 (weekly): titles/metas/FAQs matched to 28-day GSC queries ("comcast data cap", "broadcast surcharge",
# "bandwidth overage charges"). No new prices: every figure is already on the page and in its sources.
def _addfaq(slug, qa):
    f = list(BE.FEES[slug]); f[5] = list(f[5]) + [qa]; BE.FEES[slug] = tuple(f)
BE.TITLES["xfinity-data-overage"] = "Xfinity (Comcast) Data Cap: $10 per 50 GB, Max $100"
BE.DESCS["xfinity-data-overage"] = ("Comcast Xfinity data cap: on older plans with a 1.2 TB allowance, each extra 50 GB costs $10, up to $100 a month. "
                                    "Xfinity says new plans include unlimited data.")
_addfaq("xfinity-data-overage", ("Does Comcast still have a data cap?",
    "Xfinity is Comcast's brand. Some older Xfinity plans still carry a 1.2 TB monthly allowance, with $10 for each extra 50 GB, up to $100 a month. "
    "Xfinity says new Xfinity Internet plans include unlimited data. Your bill or the Xfinity app shows which you have."))
_addfaq("xfinity-data-overage", ("Is a data overage why my Xfinity bill went up $10 or more?",
    "It can be, but only if your plan has a 1.2 TB allowance and you went over it. Xfinity's support page says each extra 50 GB costs $10, up to $100 a month. Look for a data usage charge on your bill. "
    "If you see no data usage charge, the increase probably comes from something else, such as an ended promotion or a rate change. Compare your last two bills line by line."))
BE.TITLES["broadcast-tv-fee"] = "Broadcast TV Fee (Broadcast Surcharge): What It Covers"
BE.DESCS["broadcast-tv-fee"] = ("Also billed as a broadcast surcharge: a monthly charge for carrying local broadcast channels on cable TV bills. "
                                "Not a government tax; it can change mid-promotion.")
_addfaq("broadcast-tv-fee", ("Is a broadcast surcharge the same as a broadcast TV fee?",
    "Providers use different names, such as broadcast TV fee or broadcast surcharge, for a charge that covers carrying local broadcast channels. "
    "The name and amount depend on your provider, TV package and area, so check the line on your own bill."))
BE.DESCS["data-overage-fee"] = ("Overage fee on your internet bill? See who still caps data, the $10 per 50 GB blocks Cox lists, "
                                "what to say on a call and how to check your limit.")
BE.FEES["data-overage-fee"] = BE.FEES["data-overage-fee"][:6] + (list(BE.FEES["data-overage-fee"][6]) + [("FCC: broadband consumer labels", "https://www.fcc.gov/broadbandlabels")],)
# QC/fact-check 2026-12-21: cabletv.com/charter/internet now shows a Suddenlink page, so the Spectrum $21.00 amount lost its source.
_b = list(BE.FEES["broadcast-tv-fee"])
_b[3] = [(p, "Billed as a Broadcast TV Surcharge on Spectrum TV accounts (reported, Top Class Actions, July 2025); the amount varies by area and package") if p == "Spectrum" else (p, "Broadcast fee on Fios TV bills; Verizon defines it as a monthly fee charged by local programming providers that is subject to change") if p == "Verizon Fios TV" else (p, v) for p, v in _b[3]]
_b[6] = [s for s in _b[6] if "cabletv.com/charter" not in s[1]] + [("Top Class Actions: Spectrum Broadcast TV Surcharge lawsuit (July 2025)", "https://topclassactions.com/lawsuit-settlements/lawsuit-news/spectrum-cable-subscribers-file-class-action-lawsuit-over-deceptive-bill-charges/"), ("Verizon: billing glossary (broadcast fee)", "https://www.verizon.com/support/consumer/account/understand-bill/billing-glossary")]
BE.FEES["broadcast-tv-fee"] = tuple(_b)
_addfaq("data-overage-fee", ("What is a bandwidth overage charge?",
    "Another name for a data overage fee: a charge for using more data than your plan's monthly allowance, often billed in blocks such as $10 per 50 GB. "
    "Your plan's broadband label must show any data allowance and what extra data costs."))

BE.TITLES["installation-and-activation-fee"] = "Internet Installation and Activation Fee: Can You Skip It?"
BE.DESCS["installation-and-activation-fee"] = ("Internet setup fees: Spectrum reported at $65 pro or $30 self-install, Frontier $85 activation on some offers, Fios $99 waived on some. "
                                               "How to avoid one.")
BE.H1S["installation-and-activation-fee"] = "Installation and activation fee on a new internet bill: can you skip it?"
BE.LEADS["installation-and-activation-fee"] = "A one-time setup charge that some providers waive for online orders or bundles. Ask before you book a technician."
BE.EXTRA["installation-and-activation-fee"] = ('<p>Seeing a bigger first bill than expected? Setup charges are separate from the monthly price: see the '
    '<a href="/fees/modem-router-rental-fee">modem and router rental fee</a>, and for later increases our ' + TRK + '. '
    'If you are moving or switching, <a href="/fees/unreturned-equipment-fee">return rented equipment on time</a> so it does not appear on your last bill.</p>')

BE.TITLES["modem-router-rental-fee"] = "Modem and Router Rental Fee: Who Charges and How to Stop It"
BE.DESCS["modem-router-rental-fee"] = ("A monthly equipment line can add about $14 to $15 on some cable plans (reported). Which providers include the gear, "
                                       "and how your own device can remove it.")
BE.H1S["modem-router-rental-fee"] = "Modem and router rental fee: which internet providers charge it"
BE.LEADS["modem-router-rental-fee"] = "Many fiber and 5G plans include the gateway, but not all. Some cable providers bill for it, and your own compatible device can remove the charge."
BE.EXTRA["modem-router-rental-fee"] = ('<p>If you stop renting, return the old gear on time: see the '
    '<a href="/fees/unreturned-equipment-fee">unreturned equipment fee</a>. For the Spectrum router line specifically, see the '
    '<a href="/fees/spectrum-wifi-fee">Spectrum Wi-Fi fee</a>. A higher bill with no equipment line is covered in '
    '<a href="/guides/why-internet-bill-went-up">why internet bills go up</a> and our ' + TRK + '.</p>')

BE.TITLES["unreturned-equipment-fee"] = "Unreturned Equipment Fee: Avoid Charges of Up to $200"
BE.DESCS["unreturned-equipment-fee"] = ("Cancelled internet and kept the modem? Providers list charges of up to $150 to $200 per unreturned device. "
                                        "Return windows, proof to keep and how to avoid it.")
BE.H1S["unreturned-equipment-fee"] = "Unreturned equipment fee after you cancel internet"
BE.LEADS["unreturned-equipment-fee"] = "Rented modems and gateways stay the provider's property. Return them inside the stated window or the replacement cost can land on your final bill."
BE.EXTRA["unreturned-equipment-fee"] = ('<p>Own your modem and want to stop paying rent? See the '
    '<a href="/fees/modem-router-rental-fee">modem and router rental fee</a>. Weighing a switch? Compare cancellation steps in the '
    '<a href="/guides/how-to-cancel-verizon-fios">Verizon Fios</a>, <a href="/guides/how-to-cancel-frontier">Frontier</a> and '
    '<a href="/guides/how-to-cancel-centurylink">CenturyLink</a> guides.</p>')

# ---------------------------------------------------------------- helpers
def page(path, title, desc, h1, lead, body, faq, crumbs, chips, date=None, checked=None):
    return ui.shell(path, title, desc, h1, lead, body, faq, crumbs, chips, date=date or DATE, checked=checked or CHECKED, author=author.PERSON)

def faqs(lst):
    return [(q, esc(a)) for q, a in lst]

def steps(items):
    return '<ol class="steps">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def tbl(head, rows):
    return BE.table(head, [[c for c in r] for r in rows])

def a(href, text):
    return f'<a href="{href}">{esc(text)}</a>'

def src(lst, checked=None):
    return BE.srcs(lst, checked)

def short(txt):
    return f'<div class="call tip"><b>Short answer:</b> {esc(txt)}</div>'

def warn(title, txt):
    return f'<div class="call warn"><b>{esc(title)}</b>{esc(txt)}</div>'

# ---------------------------------------------------------------- 1. "why did my X bill go up" pages
WENT = {
 "xfinity": dict(slug="xfinity-bill-went-up", name="Xfinity", kw="why did my xfinity bill go up", save="/save/lower-xfinity-bill", bill="/bills/xfinity",
   short="Xfinity bills usually go up because a promotion or contract ended, and customers often report the jump at $40 to $70 a month. Other causes are a changed TV fee or equipment charge, or a lost discount such as Auto Pay. Xfinity also says some prices have increased, starting in December 2026; Cord Cutters News and CableTV.com report TV, voice and TV Box increases from December 11, 2026.",
   rows=[("December 2026", "Xfinity says \"some Xfinity prices have increased\", starting in December 2026. The page gives no dollar amounts and says TV costs are tied to programmers' price increases.", "Some services; check your bill notice", "Xfinity"),
         ("When a promotion ends", "Reviewers report the bill can rise by about $20 to $55 a month when a 12-month promotion ends, and customers on Xfinity's forum report jumps of $40 to $70.", "Customers on 12-month promotions", "Reviewer report"),
         ("During a promotion", "Xfinity says the service price stays the same during a promotional rate or minimum-term agreement, but taxes, fees and equipment charges may change.", "Everyone on a promo or price guarantee", "Xfinity"),
         ("Early 2026 onward", "New all-inclusive TV packages are reported to fold the Broadcast TV and Regional Sports fees into one price. Legacy TV packages keep them as separate lines.", "TV customers", "Reported"),
         ("Paperless + Auto Pay", "Xfinity internet customers can save $10 a month with paperless billing and automatic payments from a bank account. Losing that setup raises the bill by the same amount.", "Internet customers", "Xfinity")],
   find=["Sign in to your Xfinity account, open the latest bill and read the important information section. Xfinity points customers there for what changed.",
         "Compare the last two bills line by line: internet, TV, equipment, Broadcast TV Fee, Regional Sports Fee, add-ons and taxes.",
         "Check the end date of your promotion or price guarantee in the app. A guarantee covers the base internet rate, not fees or equipment."],
   more=[("/fees/broadcast-tv-fee", "Broadcast TV fee"), ("/fees/regional-sports-fee", "Regional sports fee"), ("/fees/modem-router-rental-fee", "Modem and router rental"), ("/fees/xfinity-data-overage", "Xfinity data overage"), ("/bills/read-xfinity-bill", "How to read your Xfinity bill")],
   faq=[("Did Xfinity raise prices in December 2026?", "Yes for some services. Xfinity says some prices have increased, starting in December 2026, without listing amounts on its public page. Cord Cutters News and CableTV.com report increases from December 11, 2026 on TV packages ($4 to $6), Xfinity Voice Premier ($40 to $45) and each TV Box ($14 to $16); internet plan prices are not on that list. We found no announced Xfinity increase for January 2027. Promotions and minimum-term agreements protect the service price but not taxes, fees or equipment."),
        ("Why did my Xfinity bill go up when my promotion has not ended?", "Fees, equipment charges, TV fees or add-ons can change during a promotion. A lost Auto Pay or paperless discount can also add $10 a month."),
        ("Does the 5-year price guarantee stop my bill from going up?", "It locks the qualifying base internet rate. Taxes, fees and equipment charges are not covered.")],
   src=[("Xfinity: price changes", "https://www.xfinity.com/pricechanges/"),
        ("Xfinity: broadcast TV and regional sports fees in new TV packages", "https://www.xfinity.com/pricechange/?linkId=110641971"),
        ("HighSpeedInternet.com: what you actually pay for Xfinity (Jan 2026)", "https://highspeedinternet.com/resources/xfinity-real-costs")]),
 "spectrum": dict(slug="spectrum-bill-went-up", name="Spectrum", kw="why did my spectrum bill go up", save="/save/lower-spectrum-bill", bill="/bills/spectrum",
   short="A large Spectrum jump often points to a promotion ending: HighSpeedInternet.com reports internet prices rise at least $20 a month then, typically $35 on plans other than Internet Advantage. Separately, Cord Cutters News reports Spectrum added $10 a month to legacy Flagship, Ultra and Gig internet plans from June and July 2026, and Wi-Fi equipment fees are reported at $5 to $10. The reported 2026 increase applied to legacy plans.",
   rows=[("June to July 2026", "Cord Cutters News reports Spectrum confirmed a $10 monthly increase for customers on legacy Flagship, Ultra and Gig internet plans. Most of those customers also got faster speeds (Flagship 400 to 500 Mbps, Ultra 600 Mbps to Gig). Legacy TV Essentials rose $4, from $31 to $35.", "Legacy plan customers", "Cord Cutters News"),
         ("July 2024", "Spectrum raised internet prices about $3 a month, and about $4 on retired plans.", "Many internet customers", "The Desk"),
         ("Promotions", "Several Spectrum tiers are introductory rates that move to a standard rate later. CableTV.com reports Spectrum price guarantees of one to three years depending on how many services you have.", "Customers on promo plans", "WhistleOut, CableTV.com (reported)"),
         ("Wi-Fi equipment", "A Spectrum-supplied Wi-Fi router is billed monthly, reported at $5 to $10 depending on the plan, and Wi-Fi pods are billed separately.", "Customers using Spectrum Wi-Fi", "CableTV.com, WhistleOut")],
   find=["Check your plan name on the bill. If it says Flagship, Ultra or Gig rather than a current plan name, you are on a legacy plan.",
         "Look for a bill message or notice. The June 2026 changes were communicated to customers before they took effect.",
         "Look for lines named Wi-Fi, Advanced Wi-Fi or Wi-Fi pod and note when they first appeared."],
   more=[("/fees/spectrum-wifi-fee", "Spectrum Wi-Fi fee"), ("/fees/broadcast-tv-fee", "Broadcast TV fee"), ("/fees/modem-router-rental-fee", "Modem and router rental"), ("/bills/spectrum-promo-ending", "Spectrum promo ending")],
   faq=[("Why did my Spectrum bill go up $10?", "If you are on a legacy Flagship, Ultra or Gig internet plan, Cord Cutters News reports Spectrum confirmed a $10 increase reported from June and July 2026. Check your plan name and bill notice."),
        ("Can I avoid the Spectrum increase?", "Reports say current Spectrum plans were not part of the 2026 increase, so ask the agent to price a current plan at your address and compare it with your legacy rate."),
        ("Does Spectrum charge for the modem?", "Spectrum's modem is included. The Wi-Fi router is billed separately if you use Spectrum's, and not at all if you use your own.")],
   src=[("Cord Cutters News: another big price hike for Spectrum customers", "https://cordcuttersnews.com/another-big-price-hike-is-coming-to-spectrum-customers/"),
        ("The Desk: Spectrum price adjustment, July 2024", "https://thedesk.net/2024/06/spectrum-tv-internet-fee-increase-july-2024/"),
        ("WhistleOut: Spectrum Internet 500 Mbps (introductory rates, Wi-Fi)", "https://www.whistleout.com/Internet/Providers/Charter-Spectrum/Fiber/Spectrum-Internet-500Mbps")]),
 "att": dict(slug="att-bill-went-up", name="AT&T", kw="at&t internet bill went up", save="/save/lower-att-internet-bill", bill="/bills/att",
   short="A $5 jump on an AT&T internet bill may match one of AT&T's dated increases: August 16, 2026 for AT&T Fiber and AT&T Internet plans activated June 9, 2024 to July 19, 2025, September 28, 2026 for Internet Air plans activated before October 2025, or December 1, 2026 for most AT&T Internet plans activated before June 2024. Plans activated outside those windows are not covered by these dates. An earlier $5 rise from December 1, 2025 was reported by Android Authority.",
   title="Why Did My AT&T Bill Go Up? $5 Increases in 2026 by Plan", desc="AT&T lists $5 internet increases dated Aug 16, Sep 28 and Dec 1, 2026, by plan type and start date. Match yours, then decide whether to stay or compare.", lead="The 2026 AT&T increases below are tied to plan type and activation date, so the fastest check is your plan name and start date.",
   rows=[("December 1, 2025", "A $5 monthly increase on home internet plans. Customers who joined within the past year and Access from AT&T customers were reported as not affected.", "Home internet customers", "Reported (Android Authority, Oct 2025)"),
         ("June 7, 2026", "New fiber plan tiers launched. Reported: the 300 Mbps entry plan at $50 a month, or $35 with a wireless bundle, and 1 Gig at $80 alone or $60 with wireless, after AutoPay discounts. The 5 Gig plan fell from $140 to $125.", "New and switching customers", "Reported (Android Authority, HighSpeedInternet.com)"),
         ("August 16, 2026", "AT&T's support page says AT&T Fiber and AT&T Internet service goes up $5 for plans activated June 9, 2024 to July 19, 2025, and that AT&T Internet plans with Access from AT&T at $15 go up $5. It was first reported from leaked internal documents.", "Customers on those plans", "AT&T"),
         ("September 28, 2026", "AT&T says AT&T Internet Air plans activated before October 2025 went up $5 a month.", "Internet Air customers", "AT&T"),
         ("December 1, 2026", "AT&T says the monthly price for most AT&T Internet plans activated before June 2024 goes up $5 a month starting December 1, 2026, phased in over one to three bill periods, so it may still be appearing on your bills. It says this does not apply to current AT&T Fiber or Internet Air plans.", "Older AT&T Internet plans", "AT&T")],
   find=["Open your bill and look in the News You Can Use section for a note about a change to your monthly plan price.",
         "Check your Auto Pay discount: AT&T has offered up to $10 off a month for bank Auto Pay and $5 for debit, applied within two bill periods after enrollment.",
         "Compare your price with the plan names AT&T sells today. A newer tier can cost less than an older one for the same speed."],
   more=[("/guides/internet-price-increases-2026", "Internet price increase tracker"), ("/fees/modem-router-rental-fee", "Modem and router rental"), ("/fees/xfinity-data-overage", "Data overage by provider")],
   faq=[("Why did my AT&T internet bill go up $5?", "AT&T's support page lists a $5 increase from August 16, 2026 on AT&T Fiber and AT&T Internet plans activated June 9, 2024 to July 19, 2025, and a $5 increase on December 1, 2026 for most AT&T Internet plans activated before June 2024. An earlier $5 increase from December 1, 2025 was reported by Android Authority."),
        ("Do I have to switch because AT&T raised my price?", "No. If your plan matches one of AT&T's dated $5 increases, the change is AT&T's listed price change, and staying may be reasonable if the new price still suits you. If you want to compare, check what other providers charge at your address and what AT&T currently charges for the same speed."),
        ("Is AT&T Fiber price locked?", "AT&T has marketed price guarantees on some plans, but customers have reported increases anyway. Read the terms of the plan you signed up for and check what the guarantee covers."),
        ("Can I get a lower AT&T bill?", "Ask about Auto Pay and paperless discounts, check whether a newer plan tier costs less, and call the number on your bill and ask for the price AT&T offers new customers for your speed.")],
   src=[("AT&T: internet price changes", "https://www.att.com/internetpricechange"),
        ("AT&T: details about your internet price change", "https://www.att.com/support/article/u-verse-high-speed-internet/KM1260426/"),
        ("Android Authority: AT&T fiber plans shake-up (June 2026)", "https://www.androidauthority.com/att-fiber-internet-plans-shake-up-3674040/"),
        ("Broadband Breakfast: AT&T launches new fiber plans (June 2026)", "https://broadbandbreakfast.com/at-t-launches-new-fiber-plans/"),
        ("HighSpeedInternet.com: AT&T changes fiber prices", "https://highspeedinternet.com/resources/att-changes-fiber-prices"),
        ("Android Authority: AT&T price hike, August 2026", "https://www.androidauthority.com/att-price-hike-august-2026-3689162/"),
        ("Android Authority: AT&T home internet price hike, December 2025", "https://www.androidauthority.com/att-home-internet-price-hike-3608156"),
        ("AT&T: AutoPay discount", "https://www.att.com/deals/autopay-discount")]),
 "verizon": dict(slug="verizon-fios-bill-went-up", name="Verizon Fios", kw="verizon fios bill went up", save="/bills/verizon", bill="/bills/verizon",
   short="A Verizon Fios bill can rise because a promotion, price guarantee or discount ended, an Auto Pay credit shrank, a miscellaneous charge increased, or TV fees such as the Fios TV broadcast fee changed. We did not find a confirmed 2026 Fios internet price increase.",
   rows=[("January 2025", "Fios customers reported a $5 increase labeled as a miscellaneous charges increase.", "Some Fios customers", "Reported"),
         ("Auto Pay credit", "Some subscribers reported their Auto Pay discount was cut by $5, which raised the bill $5.", "Some Fios customers", "Reported (PhoneArena)"),
         ("Fios TV broadcast fee", "Verizon's glossary describes it as a monthly fee charged by local programming providers for basic channels, and says it is subject to change.", "Fios TV customers", "Verizon"),
         ("November 1, 2026", "Verizon's Regulatory Charge rose from $0.21 to $0.26 per voice line. This is a wireless-line item, not Fios internet.", "Verizon Wireless lines", "Verizon"),
         ("January 7, 2027", "Verizon is raising 11 older (grandfathered) mobile phone plans by $1 or $5 a month per line from the January 7, 2027 bill cycle. Current Unlimited and Simplicity plans are not affected. This is a mobile change, and Verizon's notice does not mention Fios internet; if your bill combines Fios and wireless, it can still raise the total.", "Older Verizon mobile plans", "Verizon"),
         ("Bundles and discounts", "Discounts tied to Auto Pay or a mobile bundle disappear if you stop using the qualifying service, and the bill rises by that amount.", "Customers who changed mobile or payment setup", "General")],
   find=["Compare the last two bills and look for a changed Auto Pay or mobile-bundle credit.",
         "Check the Fios TV section for the broadcast fee and any sports fees.",
         "If your bill combines Fios and Verizon Wireless, separate the two. Wireless per-line charges are a different set of fees."],
   more=[("/fees/verizon-administrative-charge", "Verizon administrative charge"), ("/fees/broadcast-tv-fee", "Broadcast TV fee"), ("/fees/regional-sports-fee", "Regional sports fee")],
   faq=[("Why did my Verizon Fios bill go up?", "Common causes are an ended promotion or discount, a reduced Auto Pay credit, a miscellaneous charge increase reported in 2025, and TV fees. Compare the last two bills line by line."),
        ("Did Verizon raise Fios prices in 2026?", "We did not find a confirmed 2026 Fios internet price increase. Verizon did raise a wireless Regulatory Charge on November 1, 2026, and is raising 11 older mobile phone plans by $1 or $5 a line from January 7, 2027. Those are mobile changes, not Fios internet."),
        ("Is the Verizon administrative charge on my Fios bill?", "It is a per-line wireless charge. Fios internet does not carry it as a separate item.")],
   src=[("PhoneArena: Fios customers report a $5 increase (Jan 2025)", "https://www.phonearena.com/news/Second-Verizon-price-hike-announced-in-less-than-a-month_id166996"),
        ("Verizon: billing glossary (Fios TV broadcast fee)", "https://verizon.com/support/residential/account/understand-bill/billing-glossary"),
        ("Verizon: about taxes, fees and mobile surcharges", "https://www.verizon.com/support/surcharges"),
        ("Verizon: price adjustments for select mobile phone plans (Jan 7, 2027)", "https://www.verizon.com/support/legacy-plan-price-adjustments-faqs/")]),
 "cox": dict(slug="cox-bill-went-up", name="Cox", kw="why did my cox bill go up", save="/save/lower-cox-bill", bill="/bills/cox",
   short="Cox bills have gone up in 2026 from reported $5 increases on 500 Mbps and 1 Gig plans, promotions ending, and equipment and data charges. Cox is reportedly moving into Spectrum, and existing promotions are reported as being honored.",
   rows=[("Early 2026", "Price trackers report a $5 monthly increase on Cox's 500 Mbps and 1 Gig plans. Sources disagree on the exact tiers and totals.", "500 Mbps and 1 Gig plans", "Reported"),
         ("2026 merger with Spectrum", "As reported in September 2026, Cox customers keep their current pricing and equipment for now, existing promotions are honored, and customers are not forced onto Spectrum plans.", "All Cox customers", "CableTV.com"),
         ("Promotions", "Cox promotions end into a standard rate. Compare your current rate with the new-customer price shown for your address.", "Customers on promo plans", "General"),
         ("Data cap", "Cox plans have historically carried a 1,280 GB allowance with $10 per extra 50 GB. Check your plan for a cap.", "Customers on capped plans", "CableTV.com")],
   find=["Read the notice that came with your bill. Cox customers have reported notices dated close to the billing date.",
         "Check for a Panoramic Wifi or equipment line, reported at about $15 a month (HighSpeedInternet.com).",
         "Look for a data usage or overage line on your last few bills."],
   more=[("/fees/modem-router-rental-fee", "Modem and router rental"), ("/fees/xfinity-data-overage", "Data caps by provider")],
   faq=[("Why did my Cox bill go up?", "Common reasons are a promotion ending, a reported $5 increase on 500 Mbps and 1 Gig plans in early 2026, equipment rental and data overage charges."),
        ("Is Cox becoming Spectrum?", "California regulators approved the Charter-Cox merger on August 13, 2026 (Broadband Breakfast), and Light Reading reports the combined company will use Spectrum branding, pricing and packaging in Cox areas. Reports in September 2026 say Cox customers keep current pricing and equipment for now, and existing promotions are honored."),
        ("Do I have to switch to Spectrum?", "Reports say customers are not forced onto Spectrum plans, and that those who want a Spectrum plan need to call Spectrum.")],
   src=[("CableTV.com: Cox-Spectrum merger and prices", "https://www.cabletv.com/news/cox-spectrum-merger-will-price-increase"),
        ("Broadband Breakfast: CPUC approves Charter-Cox merger (Aug 13, 2026)", "https://broadbandbreakfast.com/cpuc-approves-34-5-billion-charter-cox-merger/"),
        ("Light Reading: California PUC approves Charter-Cox merger with conditions (Aug 14, 2026)", "https://www.lightreading.com/cable-technology/california-puc-stamps-charter-cox-merger-with-conditions"),
        ("CompareInternet: internet price increase 2026 tracker", "https://www.compareinternet.com/blog/internet-price-increase-2026/"),
        ("CableTV.com: internet provider data caps", "https://www.cabletv.com/internet/brand-data-caps"),
        ("Cox: data usage", "https://www.cox.com/residential/internet/learn/data-usage.html"),
        ("HighSpeedInternet.com: what you actually pay for Cox", "https://www.highspeedinternet.com/resources/cox-real-costs")]),
}

# ---------------------------------------------------------------- 2026-11-27 improvements: dollar-amount answers + retention scripts
def _amt(head, rows, note):
    return ('<h2>How much did it go up, and why?</h2>' + tbl(head, rows) + f'<p class="note">{note}</p>')

def _script(n, steps_, outcome, route):
    return (f"<h2>What to say when you call {esc(n)}</h2>"
            f"<p>{route} Have your last two bills open. You are not asking for a favor; you are asking what the company will do to keep a customer who is paying more than a new customer would.</p>"
            + steps(steps_)
            + f"<p>{outcome}</p>"
            f'<p><b>You may not need to switch.</b> If the new price is acceptable, or the call gets your bill back close to the old amount, staying put is a fine result. Only switch if it clearly saves money after the promotion ends. '
            f'More on this: <a href="/guides/internet-price-increases-2026">2026 price increase tracker</a> · <a href="/guides/why-internet-bill-went-up">why bills go up</a> · <a href="/guides/do-bill-negotiation-services-work">do negotiation services work?</a></p>')

WENT["att"].update(checked="January 1, 2027", date="2027-01-01",
 extra_links=' \u00b7 <a href="/save/att-retention-department">AT&amp;T retention call script</a> \u00b7 <a href="/guides/how-to-cancel-att">How to cancel AT&amp;T</a>')
WENT["xfinity"].update(
 checked="January 1, 2027", date="2027-01-01",
 title="Comcast Xfinity Price Increase 2026: Why Your Bill Went Up",
 desc="Comcast Xfinity price increase or a $10, $15, $30 jump? Causes, the reported Dec 11, 2026 TV, voice and TV Box increases, and what to ask. Checked Jan 1, 2027.",
 extra_links=' · <a href="/save/xfinity-retention-department">Xfinity retention call script</a> · <a href="/guides/how-to-cancel-xfinity">How to cancel Xfinity</a>',
 amounts_html=_amt(["If your bill rose by", "Most likely cause", "Source"], [
   ("<b>Any amount, from December 2026</b>", "Xfinity says some prices have increased, starting in December 2026, without dollar amounts on its public page. Check the important information section of your bill after signing in.", "Xfinity"),
   ("<b>$2 to $6 (TV, voice or TV Box)</b>", "Cord Cutters News and CableTV.com report increases from December 11, 2026: TV packages up $4 to $6 (for example TV Core $65 to $70), Xfinity Voice Premier $40 to $45, and each TV Box $14 to $16. Internet plan prices are not on that list.", "Reported (Cord Cutters News, CableTV.com)"),
   ("<b>$10</b>", "Often a lost Auto Pay or paperless credit. Xfinity says internet customers save $10 a month with paperless billing and automatic payments from a bank account. Xfinity's 5-year price guarantee also carries an extra $10 a month if you do not set up autopay from a stored bank account (paperless billing is also required). Legacy plans also add $10 for each 50 GB over a 1.2 TB limit.", "Xfinity"),
   ("<b>$15</b>", "We found no Xfinity-announced $15 increase. The $15 a month figure we found is the Pro Gateway upgrade price, so check for a new equipment line.", "Reported (CableTV.com)"),
   ("<b>$20 to $55</b>", "A promotion ending. Reviewers say promotional discounts of $20 to $55 a month can end after 12 months.", "Reported (HighSpeedInternet.com)"),
   ("<b>$30</b>", "We found no Xfinity-announced $30 increase across the board. Check for an ended promotion, a new equipment line or a changed TV fee.", "Our search of provider announcements, Nov 27, 2026"),
   ("<b>$40 to $70</b>", "Customer forum posts describe jumps of this size when a promotion or contract ended (examples in the table below).", "Customer reports")],
   "Amounts vary by plan and area. Xfinity's price guarantee locks the base internet rate, not taxes, fees or equipment."),
 script_html=_script("Xfinity", [
   "Say: \"My bill went from $___ to $___ and I want to understand why. Can you walk me through every line that changed?\"",
   "Ask for the end date of your current promotion or price guarantee, and what the monthly price is after it ends.",
   "Ask: \"What is the price for a new customer at my address for the same speed? I would like a current plan with a price guarantee.\" Xfinity sells a 5-year price guarantee on eligible new internet plans that locks the base monthly rate for 60 months (taxes and fees are extra).",
   "Ask whether paperless billing and autopay from a bank account are applied ($10 a month).",
   "If you rent a gateway, ask what it costs and whether using your own compatible modem and router removes it.",
   "If the price is still too high, say you are comparing other providers at your address and ask whether there is an offer for customers who are thinking of leaving. Do not threaten to cancel unless you are ready to.",
   "Before you hang up, get the new monthly price, how many months it lasts and what is excluded. Ask for it in writing or note the agent's name and the time."],
   "One reviewer-reported result for a cable provider (Spectrum, PCWorld, July 2025) was a drop from $68 to $45 a month for a year after the customer said they would cancel. Results vary and there is no guarantee of a discount.",
   "Xfinity publishes 1-800-XFINITY (1-800-934-6489) on its cancel page, and you can also use the Xfinity app, chat or a store. Xfinity does not publish a separate retention number that we found."),
)
WENT["spectrum"].update(
 checked="November 27, 2026", date="2026-11-27",
 title="Spectrum Price Increase 2026: Bill Up $10, $15 or $20?",
 desc="Did Spectrum raise prices in 2026? Legacy Flagship, Ultra and Gig rose $10. A $20+ jump can mean a promo ended; a $10 rise may be the Wi-Fi fee. Check.",
 lead="Start with your plan name: Flagship, Ultra or Gig may be hit by the reported legacy-plan increase, while a current plan name more likely points to an ended promotion or a Wi-Fi line.",
 extra_links=' · <a href="/save/spectrum-retention-department">Spectrum retention call script</a>',
 amounts_html=_amt(["If your bill rose by", "Most likely cause", "Source"], [
   ("<b>$10</b>", "Spectrum raised monthly rates $10 on legacy Flagship, Ultra and Gig internet packages in June to July 2026. Customers were notified in June. Current plans were not affected, and many legacy customers also got faster speeds.", "Cord Cutters News (Jul 29, 2026)"),
   ("<b>$4</b>", "Legacy TV Essentials rose from $31 to $35.", "Cord Cutters News"),
   ("<b>$2 to $4</b>", "Earlier rounds: about $3 to $4 in July 2024 and $2 on older internet plans in June 2025.", "Yahoo Finance, The Desk"),
   ("<b>$5 to $10</b>", "A Spectrum-supplied Wi-Fi router is billed monthly. A router you own removes the line.", "Reported (HighSpeedInternet.com, WhistleOut)"),
   ("<b>$15</b>", "We found no Spectrum-announced $15 increase. A jump this size can come from a promotion stepping up, a Wi-Fi or equipment line appearing, or a bundle credit ending.", "Our search of provider announcements, Nov 27, 2026"),
   ("<b>$20 or more</b>", "A promotion ending is a common cause. The reported step-up is $20 a month on Internet Advantage and typically $35 on other internet plans; TV bundles can rise too (examples in the table below).", "Reported (HighSpeedInternet.com)")],
   "We found no announced Spectrum increase for December 2026 or January 2027. Check your bill notice, which is the final word on your amount."),
 script_html=_script("Spectrum", [
   "Say: \"My bill went from $___ to $___. Which lines changed, and is my plan a legacy plan?\" Legacy plans (Flagship, Ultra, Gig) are the ones reported to have risen $10 in 2026.",
   "Ask: \"What would a current plan at my address cost for the same or better speed, and how long is the price guaranteed?\" Reports describe Spectrum price guarantees of one to three years depending on the plan, so ask for the length and what it excludes.",
   "Ask what Wi-Fi equipment you are being billed for, and say you will use your own router if that removes the charge.",
   "Ask whether any Auto Pay or bundle credit applies to your account.",
   "If the price is still too high, say you are looking at other providers at your address and ask whether there is an offer for customers who are thinking of leaving. Do not threaten to cancel unless you are ready to.",
   "Get the new monthly price, the number of months it lasts and what is excluded before you accept. Ask for it in writing or note the agent's name and the time."],
   "One reviewer-reported result (PCWorld, July 2025) was a drop from $68 to $45 a month for a full year, plus a speed increase from 400 to 500 Mbps, after the customer said they would cancel. Results vary and there is no guarantee of a discount. Spectrum is reported to charge no early termination fee on internet, so a month-to-month customer is free to leave if the answer is no.",
   "Use the phone number, chat or account sign-in shown on your Spectrum bill or at spectrum.com. We could not verify a Spectrum-published retention number, so we do not list one."),
)

WENT["xfinity"]["faq"] = WENT["xfinity"]["faq"] + [("What is xfinity.com/billchanges?", "It is Xfinity's price-change page (checked Jan 1, 2027). It says some Xfinity prices have increased, starting in December 2026, that TV costs reflect what Xfinity pays programmers, and that you should sign in and read the important information section of your bill for the details. It also says a promotional rate or minimum-term agreement keeps your service price the same until that period ends, while taxes, fees and equipment charges may change during and after it. It gives no dollar amounts for the increases. For what the bill lines mean, see our guide to reading an Xfinity bill, and for current internet prices see how much Xfinity internet costs."),
    ("What should I say if my Xfinity bill went up?", "Ask the agent which line changed, whether it is a promotion ending, a TV or equipment change or a lost $10 paperless and bank-account autopay credit, and what the monthly price is after any promotion. Then ask what a new customer pays at your address for the same speed. You may not need to switch: if the agent cannot lower the price, compare other providers at your address and decide with the numbers in front of you.")]
WENT["xfinity"]["more"] = WENT["xfinity"]["more"] + [("/bills/xfinity-internet-cost", "How much Xfinity internet costs")]
WENT["xfinity"]["src"] = WENT["xfinity"]["src"] + [("CableTV.com: Xfinity price increase December 2026 (Dec 1, 2026)", "https://www.cabletv.com/news/xfinity-price-increase-december-2026"), ("Cord Cutters News: Xfinity TV, voice and equipment increases Dec 11, 2026 (Nov 24, 2026)", "https://cordcuttersnews.com/comcast-raises-xfinity-prices-including-broadcast-tv-fees-of-over-42-a-month-for-local-abc-cbs-fox-and-nbc-in-some-areas/"),
                                                    ("Xfinity: 5-year price guarantee terms", "https://www.xfinity.com/hub/internet/5-year-price-guarantee"),
    ("Xfinity: data usage and the 1.2 TB limit on legacy plans", "https://www.xfinity.com/support/articles/data-usage-plan"),
    ("Xfinity: cancel service (phone route)", "https://www.xfinity.com/cancel"),
    ("CableTV.com: Xfinity hidden costs (Pro Gateway $15)", "https://www.cabletv.com/xfinity/hidden-costs"),
    ("PCWorld: threatening to cancel Comcast or Spectrum (July 2025)", "https://www.pcworld.com/article/2835433/got-comcast-or-spectrum-internet-nows-a-great-time-to-threaten-youll-cancel.html")]
WENT["spectrum"]["faq"] = WENT["spectrum"]["faq"] + [("Does Spectrum raise prices every year?", "Recent years have each had an increase on some plans: about $3 to $4 in July 2024 (The Desk), $2 on older internet plans in June 2025 (Yahoo Finance) and $10 on legacy Flagship, Ultra and Gig plans in June to July 2026 (Cord Cutters News). We found no announced Spectrum increase for December 2026 or January 2027."),
    ("How much does Spectrum go up after the first year?", "It depends on your offer. CableTV.com reports Spectrum price guarantees of one year for internet only, two years with a second service and three years with internet, TV and Mobile. HighSpeedInternet.com estimates Spectrum internet rises about $20 to $35 a month when the promotional price ends (third-party estimate, not Spectrum published rates). Your offer terms and bill notice show your exact rate."),
    ("Did Spectrum raise prices in 2026?", "Yes for legacy plans: Cord Cutters News reports a $10 monthly increase on legacy Flagship, Ultra and Gig internet plans in June to July 2026, and $4 on legacy TV Essentials. Current plans were not affected.")]
WENT["spectrum"]["src"] = WENT["spectrum"]["src"] + [("CableTV.com: Spectrum multi-year price guarantee", "https://www.cabletv.com/spectrum/multi-year-price-guarantee"),
    ("HighSpeedInternet.com: Spectrum cost after one year", "https://highspeedinternet.com/resources/spectrum-cost-after-one-year"),
    ("Yahoo Finance: Spectrum price changes (2024, 2025 increases)", "https://finance.yahoo.com/news/spectrum-plans-3-major-changes-190300141.html"),
    ("HighSpeedInternet.com: what you actually pay for Spectrum", "https://highspeedinternet.com/resources/spectrum-real-costs"),
    ("CableTV.com: change or cancel Spectrum service", "https://www.cabletv.com/spectrum/change-or-cancel"),
    ("PCWorld: threatening to cancel Comcast or Spectrum (July 2025)", "https://www.pcworld.com/article/2835433/got-comcast-or-spectrum-internet-nows-a-great-time-to-threaten-youll-cancel.html")]

# ---- Frontier went-up page (new)
WENT["frontier"] = dict(slug="frontier-bill-went-up", name="Frontier", kw="why did my frontier bill go up", save="/bills/frontier", bill="/bills/frontier",
   checked="November 27, 2026", date="2026-11-27",
   title="Frontier Bill Went Up? Why It Happens and What to Do (2026)",
   desc="Frontier bill went up? Common causes: a price lock ending, a lost $10 Autopay or $15 Verizon discount, or a fee. Frontier says plans are unchanged for now.",
     short="Frontier bills usually go up when a promotional rate ends and the plan moves to the everyday rate, or when a price guarantee ends because you changed plans. After Verizon completed its purchase on January 20, 2026, Frontier said that for the time being its Fiber plans stay the same. Check the notice on your bill for any change.",
   rows=[("January 20, 2026", "Verizon closed its acquisition of Frontier. Frontier says that for the time being its Fiber plans stay the same, you receive Frontier Fiber and Verizon Wireless bills separately, and you will get advance notice if systems merge. Plans may later standardize across Verizon's territory. Check your bill notice for any later change.", "All Frontier customers", "Frontier, Verizon filing"),
         ("When a promotion ends", "Frontier's billing help says your service then bills at the everyday monthly rate. HighSpeedInternet.com reports Frontier's price locks run 3 to 5 years depending on the plan and are lost if you change plans.", "Customers on promotional pricing", "Frontier; reported (HighSpeedInternet.com)"),
         ("Price guarantee limits", "Frontier markets multi-year price locks. Reviewers report the lock can end if you change plans or drop a service from a bundle, that taxes are added on top, and that Frontier may change equipment fees. We could not read Frontier's own lock terms, so check them on your order.", "Customers with a price guarantee", "Reported (HighSpeedInternet.com)"),
         ("Payment and bill fees", "Frontier's bill guide lists a fee of up to $10 for using a Frontier agent to pay by phone, plus late and returned-payment fees. Reviewers report a $10 a month Autopay discount from a bank account ($5 by card). Frontier says a paper-bill fee can apply, but we did not find the amount.", "Customers who change how they pay", "Frontier; reported (HighSpeedInternet.com)"),
         ("Mobile discount", "Frontier says an eligible Verizon mobile plan can take $15 a month off Frontier Fiber. Losing the mobile line removes the discount.", "Customers with Verizon mobile", "Frontier")],
   find=["Sign in to your Frontier account and compare the last two bills line by line: plan price, promotion or discount lines, equipment, fees and taxes.",
         "Find the date your promotion or price guarantee ends. If you changed plans after signing up, ask whether the guarantee still applies.",
         "Check that Autopay and paperless billing are still on, and that any Verizon mobile discount is still applied."],
   more=[("/bills/frontier", "Frontier fees and charges"), ("/fees/modem-router-rental-fee", "Modem and router rental")],
   faq=[("Why did my Frontier bill go up?", "The most common reason is a promotion ending, so the plan moves to the everyday rate. Other causes are a price guarantee ending after a plan change, a lost Autopay or mobile discount, or an equipment or payment fee."),
        ("Did Frontier raise prices after Verizon bought it?", "We did not confirm any Frontier residential price increase announced after the January 20, 2026 closing. Frontier says plans stay the same for now and that customers get advance notice of changes."),
        ("Can I lower my Frontier bill?", "Ask what a new customer pays at your address for the same speed, ask whether a price guarantee is available, and check your Autopay and mobile discounts. If Frontier will not move, compare other providers at your ZIP code.")],
   amounts_html=_amt(["If your bill rose by", "Most likely cause", "Source"], [
        ("<b>Varies</b>", "A promotion or price lock ending. HighSpeedInternet.com reports locks of 3 to 5 years, lost if you change plans.", "Reported (HighSpeedInternet.com)"),
        ("<b>$10 or $15</b>", "A lost Autopay credit ($10 from a bank account, reported) or a lost Verizon mobile discount ($15, Frontier).", "Frontier; reported"),
        ("<b>Any amount</b>", "We did not confirm a Frontier-announced residential increase in 2026. Check the notice on your bill.", "Our search of provider announcements, Nov 27, 2026")],
        "Frontier says it will notify you about upcoming rate changes on your bill."),
   script_html=_script("Frontier", [
        "Say: \"My bill went from $___ to $___. Can you show me which lines changed?\"",
        "Ask when your promotion or price guarantee ends and what the price is afterward.",
        "Ask: \"What do new customers pay at my address for the same speed, and is a multi-year price guarantee available to me?\" Ask what would end the guarantee, such as changing plans.",
        "Ask whether Autopay, paperless billing and any Verizon mobile discount are applied.",
        "If the price is still too high, say you are comparing other providers at your address and ask whether there is an offer for customers who are thinking of leaving.",
        "Get the new price, how long it lasts and what is excluded before you accept, and note the agent's name and the time."],
        "Results vary and there is no guarantee of a discount.",
        "Frontier's contact page directs customers to chat and lists 800-917-7489 for paying by phone and 800-921-8101 for sales. We did not find a Frontier-published billing or retention number, so use chat or the sign-in on frontier.com."),
   src=[("Frontier: Frontier and Verizon, what it means for you", "https://go.frontier.com/blog/frontier-verizon-2026-merger"),
        ("Verizon 10-Q for the period ended September 30, 2026 (Frontier closing date)", "https://www.sec.gov/Archives/edgar/data/0000732712/000073271226000052/vz-20260930.htm"),
        ("Frontier: billing FAQs", "https://frontier.com/helpcenter/billing/billing-faqs"),
        ("Frontier: understand your bill", "https://frontier.com/helpcenter/billing/how-to-understand-your-bill"),
        ("Frontier: contact us", "https://frontier.com/contact-us"),
        ("HighSpeedInternet.com: what you actually pay for Frontier", "https://www.highspeedinternet.com/resources/frontier-real-costs"),
        ("HighSpeedInternet.com: Verizon vs Frontier", "https://www.highspeedinternet.com/resources/verizon-vs-frontier")])

# ---- 2026-11-27 IMPROVE run: Cox + Verizon Fios went-up pages (only claims already sourced on these pages)
WENT["cox"].update(
 checked="November 27, 2026", date="2026-11-27",
 title="Did Cox Raise Prices? Why Your Cox Bill Went Up (2026)",
 desc="Did Cox raise prices? CompareInternet reported $5 on 500 Mbps and 1 Gig plans in early 2026. See promo, Wifi and data charges, then compare providers.",
 lead="CompareInternet reports a $5 rise on some Cox plans in 2026, but a bigger jump can trace to an ended promotion, an equipment line or data overage.",
 extra_links=' \u00b7 <a href="/guides/internet-promo-ended">When your promo ends</a> \u00b7 <a href="/guides/why-internet-bill-went-up">Why internet bills go up</a>',
 amounts_html=_amt(["If your bill rose by", "Most likely cause", "Source"], [
   ("<b>$5</b>", "Price trackers report a $5 monthly increase on Cox's 500 Mbps and 1 Gig plans in early 2026. Sources disagree on the exact tiers and totals, so treat it as reported, not confirmed by Cox.", "Reported (CompareInternet)"),
   ("<b>About $15</b>", "A Panoramic Wifi equipment rental line, reported at $15 a month once you have been a customer longer than two years.", "Reported (HighSpeedInternet.com)"),
   ("<b>$10 per extra 50 GB</b>", "Data overage. Cox says its plans include 1.25 TB (1,280 GB) a month, with extra 50 GB blocks at $10 each, up to $100 a month.", "Cox"),
   ("<b>$10 to $20</b>", "A promotion ending. Reviewers report about $10 to $20 a month more after a two-year promotion. Compare your new rate with the new-customer price shown for your address.", "Reported (HighSpeedInternet.com)")],
   "We found no Cox-announced 2026 residential increase and no merger-related price change. Your bill notice is the final word on your amount."),
 script_html=_script("Cox", [
   "Say: \"My bill went from $___ to $___. Which lines changed?\"",
   "Ask when your promotion ends and what the standard rate is afterward.",
   "Ask: \"What do new customers pay at my address for the same speed, and can I get that price or a price guarantee?\"",
   "Ask what equipment and Wi-Fi lines you are billed for, and whether using your own modem or router removes them.",
   "Ask whether you have a data allowance and whether any overage appears on your account.",
   "If the price is still too high, say you are comparing other providers at your address and ask whether there is an offer for customers who are thinking of leaving.",
   "Get the new price, how many months it lasts and what is excluded before you accept, and note the agent's name and the time."],
   "Results vary and there is no guarantee of a discount. Reports from September 2026 say Cox customers keep current pricing and equipment during the Spectrum transition and existing promotions are honored, so ask the agent to confirm yours in writing.",
   "Use the chat, phone or sign-in options shown on your Cox bill or at cox.com. We did not find a Cox-published retention number, so we do not list one."),
)
WENT["cox"]["faq"] = WENT["cox"]["faq"] + [("Did Cox raise prices in 2026?", "Possibly on some plans. CompareInternet reports a $5 monthly increase on 500 Mbps and 1 Gig plans in early 2026, though its own table shows larger cumulative changes, so check your bill's line items. We found no Cox announcement of a new residential increase tied to the Spectrum merger."),
    ("My Cox promo rate ended. How much more will I pay?", "Reviewers report about $10 to $20 a month more after a two-year promotion. Your exact price is the standard rate for your plan, so compare it with the new-customer price at your address and ask the retention team for a current offer.")]
WENT["verizon"].update(
 checked="November 27, 2026", date="2026-11-27",
 title="Verizon Fios Bill Went Up $5? Why and What to Do (2026)",
 desc="Verizon Fios bill went up $5 or more? We found no confirmed 2026 Fios internet increase. Check an ended promo, Auto Pay credit, misc. charges, TV fees.",
 lead="We did not find a confirmed 2026 Fios internet price increase, so the line that rose is more likely a credit, a miscellaneous charge or a TV fee.",
 extra_links=' \u00b7 <a href="/guides/internet-promo-ended">When your promo ends</a> \u00b7 <a href="/guides/why-internet-bill-went-up">Why internet bills go up</a>',
 amounts_html=_amt(["If your bill rose by", "Most likely cause", "Source"], [
   ("<b>$5</b>", "Fios customers reported a $5 increase labeled as a miscellaneous charges increase in January 2025. Some subscribers also reported their Auto Pay discount was cut by $5.", "Reported (PhoneArena)"),
   ("<b>TV fees</b>", "The Fios TV broadcast fee covers local broadcast channels and can change. Check the TV section of your bill.", "Verizon billing glossary"),
   ("<b>Larger jumps</b>", "A promotion, price guarantee or bundle discount ending. A mobile-bundle or Auto Pay credit disappears if you stop using the qualifying service.", "General"),
   ("<b>Any amount, 2026</b>", "We did not find a confirmed 2026 Fios internet price increase. Verizon's November 1, 2026 Regulatory Charge change is a wireless per-line item, not Fios internet.", "Our search of provider announcements, Nov 27, 2026")],
   "Your bill and the notice that came with it are the final word on your amount."),
 script_html=_script("Verizon Fios", [
   "Say: \"My Fios bill went from $___ to $___. Which lines changed?\"",
   "Ask whether an Auto Pay credit, mobile-bundle discount or promotion ended, and what the credit is now.",
   "Ask about any miscellaneous charge line and what it covers.",
   "Ask: \"What do new customers pay at my address for the same speed, and is a price guarantee available to me?\"",
   "If you have Fios TV, ask about the broadcast and sports fees and whether a cheaper package fits.",
   "If the price is still too high, say you are comparing other providers at your address and ask whether there is an offer for customers who are thinking of leaving.",
   "Get the new price, how many months it lasts and what is excluded before you accept, and note the agent's name and the time."],
   "Results vary and there is no guarantee of a discount.",
   "Use the chat, phone or sign-in options shown on your Verizon bill or at verizon.com. We did not find a Verizon-published Fios retention number, so we do not list one."),
)

def LOCAL(n):
    st = [("tx","Texas"),("ca","California"),("fl","Florida"),("ny","New York"),("ga","Georgia"),("pa","Pennsylvania"),("il","Illinois"),("oh","Ohio")]
    return (f"<h2>Check if a cheaper provider serves you</h2><p>If {esc(n)} keeps raising your price, see who else offers internet at your address. "
            "Enter your ZIP code, or pick your state.</p>"
            '<form class="yf-zip" style="max-width:360px;margin:0 0 12px" onsubmit="var z=this.z.value.trim();if(/^\\d{5}$/.test(z)){location.href=\'/internet/\'+z}return false">'
            '<input name="z" inputmode="numeric" maxlength="5" placeholder="Enter ZIP code" aria-label="ZIP code"> <button type="submit">Check providers</button></form>'
            "<p>" + " · ".join(f'<a href="/internet/{c}">{s} internet providers</a>' for c, s in st) + ' · <a href="/internet">All states</a></p>')

def CAUSES(n):
    ic = lambda d: f'<svg width="28" height="28" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#0a8f6a" stroke-width="2" stroke-linecap="round">{d}</svg>'
    c = [(ic('<path d="M4 18l6-6 4 4 6-8"/>'), "Promo ended", "Compare this month's internet line with the month your deal started."),
         (ic('<rect x="4" y="5" width="16" height="11" rx="2"/><path d="M8 20h8"/>'), "Fees or equipment", "Look for TV fees and the modem or gateway rental in the other charges."),
         (ic('<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>'), "Discount lost", "Check that Auto Pay and paperless billing are still on.")]
    return ('<style>.cz{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:22px 0 8px}.cz div{border:1px solid var(--line);border-radius:16px;padding:18px;background:#fff}'
            '.cz h3{margin:8px 0 6px;font-size:18px}.cz p{margin:0;font-size:15px;color:var(--muted)}</style>'
            f'<h2>Find the line that changed on your {esc(n)} bill</h2><div class="cz">' + "".join(f"<div>{i}<h3>{t}</h3><p>{esc(x)}</p></div>" for i, t, x in c) + "</div>")

MINICALC = ('<style>.mc{border:2px solid var(--ink);border-radius:18px;padding:22px 24px;margin:26px 0;background:#fff}.mc h2{margin:0 0 4px}.mc .r{display:flex;gap:12px;flex-wrap:wrap;align-items:flex-end}'
            '.mc label{display:flex;flex-direction:column;gap:6px;font-weight:700;font-size:15px}.mc input{width:170px;padding:12px 13px;border:1px solid #c9d3dc;border-radius:12px;font:inherit;font-weight:400}'
            '.mc button{background:var(--mint);color:#fff;border:0;border-radius:12px;padding:14px 22px;font:inherit;font-weight:700;cursor:pointer;min-height:48px}'
            '.mc .out{margin:14px 0 0;font-size:16px}.mc .big{font:800 24px var(--fd);background:#ffd84d;padding:0 6px;border-radius:6px}</style>'
            '<div class="mc"><h2>Work out your new price</h2><p class="hint" style="margin:0 0 14px;color:var(--muted)">Nothing you type is stored. <a href="/tools/promo-price-calculator">Full calculator</a></p>'
            '<div class="r"><label>Promo price ($/mo)<input id="mcA" type="number" min="0" step="0.01" placeholder="e.g. 50"></label>'
            '<label>Price after promo ($/mo)<input id="mcB" type="number" min="0" step="0.01" placeholder="e.g. 80"></label>'
            '<button type="button" id="mcGo">Calculate</button></div><p class="out" id="mcOut" aria-live="polite"></p></div>'
            '<script>(function(){var g=function(i){return document.getElementById(i)};g("mcGo").onclick=function(){var a=+g("mcA").value||0,b=+g("mcB").value||0,o=g("mcOut");'
            'if(!b){o.textContent="Enter the price after the promo.";return}var d=b-a;o.innerHTML="Your bill goes "+(d>=0?"up":"down")+" by <span class=big>"+(d>=0?"+":"-")+"$"+Math.abs(d).toFixed(2)+"/mo</span> \u00b7 $"+Math.abs(d*12).toFixed(0)+" a year."+(d>0?" <a href=\'/#zipfinder\'>See cheaper providers at your ZIP</a> or call <a href=\'tel:+18884915666\'>(888) 491-5666</a>.":"")}})()</script>')


# ---------------------------------------------------------------- real customer reports ("What customers are seeing")
SEEN = {
 "spectrum": ("HighSpeedInternet.com reports that Spectrum internet prices rise at least $20 a month when a promotion ends, more than the $10 legacy-plan increase. Individual reports are below.",
   [("Promo ended (internet)", "$85 &rarr; about $105 before tax", "Reddit r/Spectrum, via The Cool Down", "https://www.thecooldown.com/?p=795341", "Sep 2026"),
    ("TV, internet and phone bundle", "$209.88 &rarr; $221.43, then quoted $237 when the promo year ends", "QVC community forum", "https://community.qvc.com/t5/Community-Chat/My-Spectrum-Bill-Went-Up/m-p/5917505/highlight/true", "Customer report"),
    ("Promo ended", "+$30 a month (22%)", "ABC Action News (Tampa)", "https://www.tampabay28.com/money/consumer/taking-action-for-you/spectrum-raising-rates-on-almost-everyone-in-some-cases-customers-say-they-are-shocked", "Older report"),
    ("Price-guarantee plans", "Customers say bills rose during the guarantee from fees such as the broadcast TV surcharge", "The Cool Down", "https://www.thecooldown.com/?p=798828", "2026")]),
 "xfinity": ("In the Xfinity forum posts below, customers report jumps of $40 to $70 a month when a promotion or contract ended, in one case nearly four times the old price.",
   [("First-year promo ended", "$20 &rarr; $59", "Xfinity community forum", "https://forums.xfinity.com/conversations/billing/first-year-promotional-rate-ended-and-xfinity-internet-plan-increased-from-20-59/677ef5f3121aae71d76a3e6d", "Jan 2025"),
    ("Promo ended, no notice seen", "$25 &rarr; $95", "Xfinity community forum", "https://forums.xfinity.com/conversations/customer-service/rapid-price-increases-with-no-warning/67fd1c6389747f592311d3c0", "Apr 2025"),
    ("2-year contract ended", "$88 &rarr; $137", "Xfinity community forum", "https://forums.xfinity.com/conversations/email/extremely-frustrated-with-xfinity-service-need-immediate-resolution/688e67eca7bb62331b9757dc", "Aug 2025"),
    ("Long-running promo ended", "$70 &rarr; $121 (+73%)", "Xfinity community forum", "https://forums.xfinity.com/conversations/billing/bill-went-up-by-50-with-no-warning/64c2854abe1840784489cbfa", "Jul 2023")]),
 "cox": ("Reviewers report Cox bills rising about $10 to $20 a month after a two-year promotion (HighSpeedInternet.com), and some customers say their bill rose during a price guarantee.",
   [("Promo ended", "$69 &rarr; $100", "Cox community forum", "https://forums.cox.com/conversations/internet/cox-screwed-me-on-my-bill/6915e009f14c480f4edd6855", "Nov 2025"),
    ("Promotional package expired", "+$60 a month", "Cox community forum", "https://forums.cox.com/discussions/internet/frustrating-experience-with-cox-cable-poor-customer-service-and-misleading-offer/153810", "Customer report"),
    ("Internet-only plan, promo ended", "$69.99 &rarr; about double", "Cox community forum", "https://forums.cox.com/discussions/internet/rip-off/150683", "Customer report"),
    ("During a 3-year rate guarantee", "+$17 a month, 4 months in", "Cox community forum", "https://forums.cox.com/conversations/tv/rate-increase-complaint/693f4f85134b1d5bad8b2dc2", "Dec 2025")]),
 "att": ("News coverage shows repeated $5 AT&T increases that add up over a few years, rather than one large jump.",
   [("Price change on home internet", "+$5 a month", "Android Authority", "https://www.androidauthority.com/att-home-internet-price-hike-3608156", "Dec 2025"),
    ("Plans started Jun 2024 – Jul 2025", "+$5 a month (reported from internal documents)", "GSMArena", "https://www.gsmarena.com/at_t_is_raising_prices_next_month_leaked_document_reveals-news-73798.php", "Aug 2026"),
    ("All increases 2022 – 2026", "$5 to $12 each time", "TalkAndroid", "https://www.talkandroid.com/528467-att-will-raise-prices/", "2026")]),
 "verizon": ("Verizon Fios customers mostly report small $5 increases that show up as a charge or a smaller discount, not a large jump.",
   [("Miscellaneous charges increase", "+$5 a month", "PhoneArena (Reddit reports)", "https://www.phonearena.com/news/Second-Verizon-price-hike-announced-in-less-than-a-month_id166996", "Jan 2025"),
    ("Auto Pay discount cut", "Discount reduced by $5, so the bill rose $5", "PhoneArena (Reddit reports)", "https://www.phonearena.com/news/Second-Verizon-price-hike-announced-in-less-than-a-month_id166996", "Jan 2025")]),
}

def SEENBOX(k, n):
    if k not in SEEN: return ""
    lead, rows = SEEN[k]
    return ('<style>.seen{border:1px solid var(--line);border-left:5px solid #e5484d;border-radius:16px;padding:18px 20px;margin:22px 0;background:#fff}'
            '.seen h2{margin:0 0 6px}.seen p{margin:0 0 12px}.seen td,.seen th{font-size:15px}</style>'
            f'<div class="seen"><h2>What {esc(n)} customers are actually seeing</h2><p>{esc(lead)}</p>'
            + tbl(["Situation", "Bill change", "Reported by", "When"],
                  [(esc(a_), f"<b>{b_}</b>", f'<a href="{u}" rel="nofollow noopener" target="_blank">{esc(c_)}</a>', esc(w)) for a_, b_, c_, u, w in rows])
            + '<p style="margin:10px 0 0;font-size:14px;color:var(--muted)">Customer and news reports, not official prices. Your amount depends on your plan, market and promotion. <a href="#report">Report your own increase</a>.</p></div>')


def COMPARE(n):
    return ('<style>.cmp{border:3px solid var(--mint);border-radius:20px;padding:22px 24px;margin:24px 0;background:#f3fdf8}.cmp h2{margin:0 0 6px}'
            '.cmp form{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 10px}.cmp input{flex:1 1 180px;max-width:260px;padding:14px;font-size:18px;border:1px solid #c9d3dc;border-radius:12px}'
            '.cmp button{background:var(--mint);color:#fff;border:0;border-radius:12px;padding:14px 22px;font:inherit;font-weight:800;cursor:pointer;min-height:50px}'
            '.cmp ul{margin:8px 0 0;padding-left:20px}.cmp li{margin:2px 0}</style>'
            f'<div class="cmp" id="compare"><h2>Don\'t just pay it: compare every provider at your address</h2>'
            f'<p style="margin:0">New-customer prices from other providers at your address are often lower than what {esc(n)} charges you after a promotion. '
            'Enter your ZIP to see every provider, their starting prices, and how your bill compares.</p>'
            '<form id="zfForm" onsubmit="var z=this.z.value.trim();if(/^\\d{5}$/.test(z)){location.href=\'/internet/\'+z+\'#billcheck\'}return false">'
            '<input name="z" inputmode="numeric" maxlength="5" placeholder="Your ZIP code" aria-label="ZIP code"><button type="submit">Compare providers</button></form>'
            '<ul><li>Fiber, 5G home internet and cable options in one list</li><li>Your bill graded against local prices</li><li>Free, no sign-up</li></ul>'
            f'<p style="margin:10px 0 0">Prefer to talk it through? Call <a href="tel:+18884915666"><b>(888) 491-5666</b></a> and a real person compares plans at your address with you. This is YourBillCheck\'s independent comparison line, not {esc(n)} customer service.</p></div>')

def build_went(save):
    for k, d in WENT.items():
        n = d["name"]; path = "/bills/" + d["slug"]
        links = " · ".join(a(h, t) for h, t in d["more"])
        body = (author.box(d.get("checked", CHECKED)) + short(d["short"]) + d.get("amounts_html", "") + SEENBOX(k, n) + COMPARE(n) + CAUSES(n) + MINICALC
                + f"<h2>What changed on {esc(n)} bills</h2>"
                + tbl(["When", "What changed", "Who it affects", "Source"], [(f"<b>{esc(w)}</b>", esc(x), esc(y), esc(z)) for w, x, y, z in d["rows"]])
                + f"<h2>How to find out why your {esc(n)} bill went up</h2>" + steps([esc(s) for s in d["find"]])
                + d.get("script_html", "") + BR.box(BR.key_from_path(path), n)
                + f"<h2>If you would rather stay with {esc(n)}</h2><p>If you want to stay with {esc(n)}, these steps can trim the bill:</p><ol class=\"steps\">" + "".join(f"<li>{esc(t)}</li>" for t in BB.B[k]["tips"]) + "</ol>"
                + f'<p><a href="#compare">Compare providers at your address first</a> · <a href="{d["save"]}">Lower your {esc(n)} bill</a> · <a href="{d["bill"]}">Full {esc(n)} fee guide</a> · <a href="/guides/internet-price-increases-2026">2026 price increase tracker</a>{d.get("extra_links", "")}</p>'
                + f"<h2>Related charges</h2><p>{links}</p>" + LOCAL(n) + BB.call_cta(n) + src(d["src"], d.get("checked")))
        TITLE_OVERRIDE = {"spectrum": "Spectrum Bill Went Up? Why and How to Lower It (2026)",
                          "att": "AT&T Bill Went Up? Why and How to Lower It (2026)"}
        title = d.get("title") or TITLE_OVERRIDE.get(k, f"Why Did My {n} Bill Go Up? What Changed in 2026")
        save(path, page(path, title, d.get("desc") or f"Why your {n} bill went up: price increases, promotions ending, fees and lost discounts, with dates and sources. Checked {d.get('checked', CHECKED)}.",
             f"Why did my {n} bill go up?", d.get("lead") or f"What changed on {esc(n)} bills, how to find the line that rose, and what to do about it.", body, faqs(d["faq"]),
             [("Home", SITE + "/"), ("Lower your bill", SITE + "/bills"), (f"{n} bill went up", SITE + path)], ["Bill increase", "Sources listed"], date=d.get("date"), checked=d.get("checked")))

# ---------------------------------------------------------------- 2. "lower your X bill" pages
SAVE = {
 "xfinity": dict(slug="lower-xfinity-bill", name="Xfinity", went="/bills/xfinity-bill-went-up", bill="/bills/xfinity", ret="/save/xfinity-retention-department",
   title="Will Xfinity Lower My Bill? How to Lower a Comcast Bill",
   desc="Will Xfinity lower your bill? What to ask for: $10 a month off for paperless plus bank Auto Pay, price guarantee plans, gateway and data lines, call script.",
   lead="Xfinity is Comcast's brand, so this applies to a Comcast bill too. Start with the Xfinity-specific lines: promotion end date, the price guarantee, Auto Pay credit, gateway rental and any data allowance. Calling is optional; compare providers too.",
   faq=("Does Xfinity's Auto Pay credit apply to every plan?", "Xfinity has said internet customers can save $10 a month with paperless billing and automatic payments from a bank account. Check your bill or account to see whether your plan receives it, since terms can differ by plan and date."),
   faq_extra=[("Will Xfinity lower my bill if I call?", "It may, but there is no guarantee. We did not find a published Xfinity promise to cut an existing bill on request. Xfinity does publish a $10 a month saving for internet customers who use paperless billing and Auto Pay from a bank account. It also lists a 5-year price guarantee for new internet customers, so ask whether your account can get it. If your bill shows a separate gateway rental line or data overage charges, ask whether your own compatible modem or a current plan with unlimited data would remove them; newer plans may already include the gateway, so there may be nothing to save. Write down the new price and start date."),
              ("Can I lower my Comcast bill without switching providers?", "Possibly. You can try several things before switching. Comcast is the company behind Xfinity, so the same steps apply to a residential Comcast bill: check your promotion end date, Auto Pay and paperless credits, any gateway rental and data lines, then ask for a current plan. If the quoted price does not move, compare other providers at your address before you decide. Switching is an option, not a requirement.")],
   short="To lower an Xfinity bill, check your promotion end date, ask for a current plan with a price guarantee, turn on paperless billing plus bank Auto Pay to save $10 a month, drop legacy TV fees, and use your own modem. If Xfinity will not move, compare other providers at your address.",
   asks=[("Move me to a current plan with a price guarantee", "Xfinity lists its 5-year price guarantee for new Xfinity Internet customers, so ask whether your account can move to it. It locks the base monthly rate, which includes the Xfinity Gateway and unlimited data, for 60 months; taxes, fees and installation charges are not covered."),
         ("Apply the Auto Pay and paperless credit", "Xfinity says internet customers save $10 a month with paperless billing and automatic payments from a bank account."),
         ("Price an all-inclusive TV package", "Xfinity announced its national video plans on December 10, 2025 with one all-in price that includes major fees, and $10 a month off when bundled with Xfinity Internet. Ask whether that costs less than your legacy package plus its separate fee lines."),
         ("Remove equipment rental", "If you rent a gateway, a compatible modem you own removes that line. Check your plan: some include the gateway."),
         ("Move me off a data allowance", "Legacy plans can have a 1.2 TB allowance. Xfinity says that after one courtesy month in 12 months, overage is $10 for each 50 GB, up to $100 a month. Ask for a current plan with unlimited data."),
         ("Ask about bundled mobile offers", "Xfinity has run offers with mobile lines included with internet. Ask what is available now, and what the price is when the offer ends.")],
   alt="If Xfinity will not match what new customers pay, check which fiber and 5G home internet providers report service at your ZIP code. Check each provider's equipment and fee lines, not only the monthly price.",
   src=[("Xfinity: price changes", "https://www.xfinity.com/pricechanges/"),
        ("Xfinity: data usage and overage", "https://www.xfinity.com/support/internet/data-usage-exceed-usage"),
        ("HighSpeedInternet.com: what you actually pay for Xfinity (Jan 2026)", "https://highspeedinternet.com/resources/xfinity-real-costs"),
        ("FindCheapBroadband: Xfinity 5-year price guarantee", "https://findcheapbroadband.com/blog/xfinity-internet-price-increase-2026/"),
        ("Comcast press release: Xfinity national video plans (Dec 10, 2025)", "https://www.nasdaq.com/press-release/comcasts-xfinity-launches-national-video-plans-best-entertainment-experience-one")]),
 "spectrum": dict(slug="lower-spectrum-bill", name="Spectrum", went="/bills/spectrum-bill-went-up", bill="/bills/spectrum", ret="/save/spectrum-retention-department",
   title="Lower Your Spectrum Bill: Legacy Plan, Wi-Fi Fee, Price Lock",
   desc="Spectrum bill too high? Reported ways to lower it: legacy vs current plan, router Wi-Fi fee, price-lock terms, and when comparing may help more than calling.",
   lead="On a Spectrum bill, three lines are worth checking first: a legacy plan rate, a Wi-Fi router fee and the price-lock terms. Then decide whether to call or compare.",
   faq=("Do I have to pay Spectrum's Wi-Fi router fee?", "BroadbandNow reports that Spectrum charges a monthly Wi-Fi fee when you use its router, and that using your own router avoids that fee; it reports the modem as included. Check your bill, since fees change by plan and date."),
   short="To lower a Spectrum bill, ask to move from a legacy plan to a current plan, use your own router to remove the Wi-Fi fee, check the price lock on the new plan, and mention fiber or 5G home internet if they are available at your address.",
   asks=[("Move me from a legacy plan to a current plan", "Reports say the 2026 $10 increase applied to legacy Flagship, Ultra and Gig plans and not to current plans. Ask the agent to price Internet 500 or 1 Gig at your address and compare it with your legacy rate."),
         ("Confirm the price guarantee", "Spectrum has offered one-year and three-year price guarantees depending on plan and date. Ask for the length in writing and what it excludes."),
         ("Remove the Wi-Fi fee", "A Spectrum router is billed monthly, reported at $5 to $10. A router you own removes the fee. The modem is included either way."),
         ("Apply Auto Pay credits", "Reviewers report a monthly credit for Auto Pay. Ask what your account qualifies for."),
         ("Price a mobile bundle", "Reports describe Spectrum internet starting at $30 a month for 500 Mbps when bundled with mobile or video. Ask whether that offer is available to existing customers and what it costs after the promotion."),
         ("Mention fiber or 5G home internet", "Customers who say they are considering switching to a fiber provider or 5G home internet have reported receiving temporary discounts.")],
   alt="If Spectrum will not move on price, compare the cheapest plans at your address from other providers, but check the price after the promotion ends and what is excluded from any price lock.",
   src=[("Cord Cutters News: Spectrum $10 increase (legacy plans)", "https://cordcuttersnews.com/another-big-price-hike-is-coming-to-spectrum-customers/"),
        ("Yahoo Finance: Spectrum revamps internet service (price lock, $30 bundle)", "https://finance.yahoo.com/news/spectrum-plans-3-major-changes-190300141.html"),
        ("BroadbandNow: Spectrum Internet deals (Wi-Fi fee, own router)", "https://broadbandnow.com/Spectrum-Internet-deals"),
        ("HighSpeedInternet.com: what you actually pay for Spectrum", "https://highspeedinternet.com/resources/spectrum-real-costs")]),
 "att": dict(slug="lower-att-internet-bill", name="AT&T Internet", went="/bills/att-bill-went-up", bill="/bills/att", ret="/save/att-retention-department",
   title="Lower Your AT&T Internet Bill: Auto Pay, Fiber Tier, Bundle",
   desc="AT&T has offered an Auto Pay discount of up to $10 a month on some plans. How to check your AT&T internet bill, fiber tier, bundle pricing, and when to switch.",
   lead="For AT&T the first checks are Auto Pay, whether your fiber tier still fits, and bundle pricing. Compare other providers at your address if the numbers do not move.",
   faq=("How much can AT&T Auto Pay take off an internet bill?", "AT&T has offered an Auto Pay discount on some internet plans; its support page has listed up to $10 a month, with a smaller amount for some payment methods. Amounts and timing vary by plan, so confirm on your AT&T account."),
   short="To lower an AT&T internet bill, enroll in Auto Pay and paperless billing, check whether a newer fiber tier costs less than your current plan, ask the loyalty team about the new-customer price in your area, and compare wireless bundle pricing.",
   asks=[("Apply the Auto Pay discount", "AT&T has offered up to $10 a month off for bank Auto Pay, $5 for a debit card, and $5 with the AT&T Points Plus card from Citi. AT&T says it applies within two bill periods."),
         ("Move me to the cheapest current fiber tier that covers my use", "AT&T simplified its fiber plans on June 7, 2026. Reports put the entry plan at $50 a month, or $35 with bundle discounts, so an older, faster-than-needed plan may cost more."),
         ("Price the wireless bundle", "Reports say the 1 Gig fiber plan is $80 alone and $60 with a qualifying wireless plan. Only worth it if you would keep the wireless plan anyway."),
         ("Ask the loyalty department", "Customers have reported that calling the loyalty team after a $5 increase sometimes produced a credit or lower rate."),
         ("Check data allowance", "Some AT&T Internet plans carry a 1,024 GB allowance with $10 per 50 GB overage; faster plans are unlimited.")],
   alt="If AT&T will not budge, check which other providers report service at your address. Compare the price after any promotion ends, not only the first-year price.",
   src=[("AT&T: details about your internet price change", "https://www.att.com/support/article/u-verse-high-speed-internet/KM1260426/"),
        ("Android Headlines: AT&T price increase and Auto Pay discounts", "https://www.androidheadlines.com/2025/10/att-home-internet-home-internet-price-rise-again.html"),
        ("HighSpeedInternet.com: AT&T changes fiber prices", "https://highspeedinternet.com/resources/att-changes-fiber-prices"),
        ("PhoneArena: AT&T hikes home internet price, loyalty call", "https://www.phonearena.com/news/at-t-hikes-home-internet-price-again_id174968")]),
 "cox": dict(slug="lower-cox-bill", name="Cox", went="/bills/cox-bill-went-up", bill="/bills/cox",
   short="To lower a Cox bill, compare your rate with the new-customer price for your address, ask about equipment and data charges, and ask what changes as Cox moves into Spectrum. Existing promotions are reported to be honored.",
   asks=[("Quote the new-customer price", "Cox, like most cable providers, offers lower prices to new customers. Look up the price for your address and quote it to the retention team."),
         ("Remove equipment rental", "Allconnect reported the Cox Panoramic Wifi gateway rental at $13 a month (February 2025). Cox says you can use your own modem and router, though it will not support your home network unless you rent its gateway."),
         ("Check the data allowance", "Cox's data page lists a 1.25 TB allowance with $10 per extra 50 GB, up to $100 a month, on capped plans. Cox says that from September 16, 2026, unlimited data is included in new Spectrum Internet plans; customers still on a Cox Internet plan keep the 1.25 TB allowance unless they add data or upgrade. Ask which plan you are on and what upgrading would cost."),
         ("Ask about the Spectrum transition", "Reports in September 2026 say Cox customers keep current pricing and equipment for now, are not forced onto Spectrum plans, and can call Spectrum to switch. Ask for the price both ways before deciding."),
         ("Keep your promotion terms", "Reports say existing promotions and commitments will be honored. Ask for your end date in writing.")],
   alt="If Cox will not move on price, compare fiber and 5G home internet where available. Check each provider's price after the promotion ends.",
   title="Lower Your Cox Bill: What to Ask For and What to Say",
   desc="How to lower a Cox bill: quote the new-customer price, ask about the gateway rental (reported at $13/mo), check data charges and what the Spectrum move changes.",
   src=[("CableTV.com: Cox-Spectrum merger and prices", "https://www.cabletv.com/news/cox-spectrum-merger-will-price-increase"),
        ("Cox: data usage (1.25 TB allowance, $10 per 50 GB, $100 max)", "https://www.cox.com/residential/internet/learn/data-usage.html"),
        ("Allconnect: Cox Panoramic Wifi ($13/mo rental, Feb 2025)", "https://www.allconnect.com/providers/cox-communications/panoramic-wifi"),
        ("Cox: Panoramic Wifi (own equipment and support)", "https://cox.com/residential/internet/panoramic-wifi.html"),
        ("Cox: unlimited data on new Spectrum Internet plans from Sept 16, 2026", "https://www.cox.com/residential/internet/add-internet-data.html"),
        ("CompareInternet: internet price increase 2026 tracker", "https://www.compareinternet.com/blog/internet-price-increase-2026/")]),
}

def build_save(save):
    for k, d in SAVE.items():
        n = d["name"]; path = "/save/" + d["slug"]
        body = (author.box(CHECKED) + short(d["short"])
                + f"<h2>What to ask {esc(n)} for</h2>"
                + tbl(["Ask for", "Why it can work"], [(f"<b>{esc(x)}</b>", esc(y)) for x, y in d["asks"]])
                + "<h2>A 30-minute plan</h2>" + steps([
                    "Pull your last two bills and note the total, the plan name and every fee line.",
                    f"Look up what new customers pay for similar speed at your address, and write down the plan name and price.",
                    f"Call {esc(n)} and ask for the retention or loyalty team. Use the script below.",
                    "Write down the rep's name, the new price, the date it starts and how long it lasts.",
                    "Check the next bill to confirm the change appeared."])
                + "<h2>What to say</h2>" + BB.SCRIPT
                + "<h2>If they say no</h2>" + f"<p>{esc(d['alt'])}</p>"
                + f'<p><a href="{d["went"]}">Why did my {esc(n)} bill go up?</a> · <a href="{d["bill"]}">{esc(n)} fee guide</a> · <a href="/compare">Compare providers</a> · <a href="/guides/internet-promo-ended">When your promo ends</a> · <a href="/guides/internet-price-increases-2026">2026 price increase tracker</a>' + (f' · <a href="{d["ret"]}">{esc(n)} retention department</a>' if d.get("ret") else '') + '</p>'
                + BB.call_cta(n) + src(d["src"]))
        title = d.get("title") or f"How to Lower Your {n} Bill: What to Ask For and What to Say"
        save(path, page(path, title, d.get("desc") or f"How to lower your {n} bill: the discounts to ask for, a call script, and what to do if the answer is no. Sources listed, checked {CHECKED}.",
             f"How to lower your {n} bill", d.get("lead") or f"What to ask for, what to say, and what to do if {esc(n)} will not move on price.", body,
             faqs(([d["faq"]] if d.get("faq") else []) + list(d.get("faq_extra", [])) + [(f"Can I really lower my {n} bill by calling?", f"Sometimes. Ask for the retention or loyalty team and quote the new-customer price for your address. Offers vary, and you should confirm the price, the start date and the length in writing."),
                   (f"What is the best time to call {n}?", "Before your promotion or price guarantee ends. Set a reminder 30 to 60 days ahead."),
                   ("Is it worth switching instead?", "If another provider reports service at your address for less over the full term, including the price after any promotion, switching can save more than negotiating.")]),
             [("Home", SITE + "/"), ("Lower your bill", SITE + "/bills"), (f"Lower your {n} bill", SITE + path)], ["Lower my bill", "Sources listed"]))

# ---------------------------------------------------------------- 3. guides
def build_guides(save):
    # --- why did my internet bill go up
    reasons = [("Your promotion ended", "Most internet plans start at a discounted price for 12 or 24 months. When it ends the plan moves to the standard rate. Xfinity reviewers report a rise of about $20 to $55 a month."),
               ("Your provider raised prices", "Providers raise rates on existing customers, often on older plans. AT&T raised Fiber and Internet prices $5 on August 16, 2026 for plans activated June 2024 to July 2025. It also says most AT&T Internet plans activated before June 2024 rise $5 starting December 1, 2026, phased in over one to three bill periods, so it may still be appearing on bills. Cord Cutters News reported a $10 increase on Spectrum legacy internet plans in mid-2026."),
               ("A price guarantee does not cover everything", "Price locks cover the base plan rate. Xfinity says taxes, fees and equipment charges may change during and after a promotion or minimum-term agreement."),
               ("Equipment or Wi-Fi fees started", "A modem, gateway, router or Wi-Fi pod is billed monthly by some providers. Spectrum bills its Wi-Fi router separately on some plans; check your bill for the amount."),
               ("TV fees changed", "Broadcast TV and regional sports fees sit outside the package price on many TV plans and can change."),
               ("You lost a discount", "Auto Pay, paperless and bundle discounts disappear when you stop using the qualifying service. Xfinity offers $10 a month for paperless billing plus bank Auto Pay."),
               ("You went over a data cap", "Xfinity legacy plans charge $10 per 50 GB over 1.2 TB, up to $100 a month. Most large providers now offer unlimited data."),
               ("One-time charges", "Late fees, installation, activation, reconnection and unreturned equipment appear as single lines. Check whether the increase appears in one month only."),
               ("Taxes and recovery fees moved", "Provider recovery fees and local taxes change independently of the plan price.")]
    body = (author.box("November 27, 2026") + short("Internet bills usually go up for one of nine reasons: a promotion ended, the provider raised the price, a fee or equipment charge changed, a discount was lost, a data or one-time charge appeared, or taxes and recovery fees moved. Comparing your last two bills line by line shows which.")
            + "<h2>The 9 common reasons</h2>"
            + "".join(f"<h3>{i}. {esc(t)}</h3><p>{esc(x)}</p>" for i, (t, x) in enumerate(reasons, 1))
            + "<h2>Find your reason in 5 minutes</h2>" + steps(["Open your last two bills side by side.", "Compare the plan price first. If it is the same, the change is in fees or add-ons.",
                "Compare each fee line. Note any new line and the month it appeared.", "Check the bill message or notice for a rate change.", "Check the date your promotion or price guarantee ends."])
            + "<h2>What to say when you call</h2>"
            + '<div class="call tip"><b>What to say when you call</b>"My bill went from [old amount] to [new amount]. Which line changed, and on what date? Is my promotion or price guarantee still active, and when does it end? What do you charge a new customer for my speed, and can you match it or move me to a current plan? Before I change anything, what would my total be with taxes and fees, and would I lose my promotion or price guarantee or start a new contract?"</div>'
            + "<p>Write down the rep's name and the new total. You may not need to switch: if the rise is a lost Auto Pay credit or a one-time charge, a call or an account setting may fix it. Compare other providers at your address if the answer is a higher price with no way to lower it, and check for an early termination fee before you switch.</p>"
            + "<h2>Provider-specific guides</h2><div class=\"grid\">"
            + "".join(f'<a class="card" href="/bills/{d["slug"]}"><b>{esc(d["name"])} bill went up</b><span>What changed and how to check</span></a>' for d in WENT.values()) + "</div>"
            + f'<p><a href="/fees">All hidden fees explained</a> · <a href="/guides/internet-price-increases-2026">2026 price increase tracker</a> · <a href="/guides/internet-promo-ended">When your promo ends</a></p>'
            + '<p><b>Ready to call?</b> Call scripts: <a href="/save/xfinity-retention-department">Xfinity</a> · <a href="/save/spectrum-retention-department">Spectrum</a> · <a href="/save/att-retention-department">AT&amp;T</a>. Thinking of leaving: <a href="/guides/how-to-cancel-xfinity">cancel Xfinity</a> · <a href="/guides/how-to-cancel-att">cancel AT&amp;T</a> · <a href="/guides/how-to-cancel-frontier">cancel Frontier</a> · <a href="/guides/how-to-cancel-verizon-fios">cancel Verizon Fios</a> · <a href="/guides/how-to-cancel-cox">cancel Cox</a> · <a href="/guides/how-to-cancel-t-mobile-home-internet">cancel T-Mobile Home Internet</a> · <a href="/save/lower-verizon-fios-bill">lower Verizon Fios</a> · <a href="/save/lower-centurylink-bill">lower CenturyLink</a> · <a href="/save/lower-starlink-bill">lower Starlink</a> · <a href="/fees/xfinity-moving-transfer-fee">Xfinity moving fee</a> · <a href="/guides/how-to-cancel-optimum">cancel Optimum</a> · <a href="/guides/how-to-cancel-centurylink">cancel CenturyLink</a> · <a href="/bills/centurylink-bill-went-up">CenturyLink price increase</a> · <a href="/save/lower-optimum-bill">lower your Optimum bill</a>. Satellite: <a href="/bills/starlink-bill-went-up">Starlink price increase</a>.</p>'
            + BB.call_cta("internet") + src([("Xfinity: price changes", "https://www.xfinity.com/pricechanges/"),
                                           ("AT&T: details about your internet price change", "https://www.att.com/support/article/u-verse-high-speed-internet/KM1260426/"),
                                           ("Cord Cutters News: Spectrum $10 increase", "https://cordcuttersnews.com/another-big-price-hike-is-coming-to-spectrum-customers/"),
                                           ("HighSpeedInternet.com: what you actually pay for Xfinity", "https://highspeedinternet.com/resources/xfinity-real-costs"),
                                           ("Xfinity: data usage and overage", "https://www.xfinity.com/support/internet/data-usage-exceed-usage")], "November 27, 2026"))
    p = "/guides/why-internet-bill-went-up"
    save(p, page(p, "Why Did My Internet Bill Go Up? 9 Reasons to Check", "Internet bill up $10, $15 or more? Nine common reasons, from an ended promo to a new fee or lost discount, a 5-minute way to find yours, and what to do next.",
         "Why did my internet bill go up?", "Nine common reasons, and a 5-minute way to find yours.", body,
         faqs([("Why did my internet bill go up for no reason?", "There is almost always a reason on the bill: an ended promotion, a rate increase, a new fee or a lost discount. Comparing the last two bills line by line shows it."),
               ("Can my provider raise my price during a contract?", "A promotional rate or minimum-term agreement may protect the service price, but taxes, fees and equipment charges can still change. Read the terms of your agreement."),
               ("How much notice do providers give?", "Providers may note changes on the bill or in a separate notice. Check the bill message or important information section."),
               ("My internet bill went up $15. What caused it?", "A $15 rise can come from one of the reasons above, or from two or more smaller changes adding up. Put your last two bills side by side and look for a line that changed, a new fee, or a credit or discount that is missing. Those differences should add up to about $15 and point to the cause. If you cannot tell, call the number on your bill and ask which line changed and on what date.")]),
         [("Home", SITE + "/"), ("Guides", SITE + "/guides"), ("Why did my internet bill go up?", SITE + p)], ["Pillar guide", "Sources listed"], date="2026-11-27", checked="November 27, 2026"))

    # --- 2026 price increase tracker
    trows = [("Verizon Wireless", "$1 or $5 a month per line on 11 older (grandfathered) mobile phone plans, from the January 7, 2027 bill cycle. Verizon says its current Unlimited and Simplicity plans are not affected. This is a mobile change; Verizon's notice does not mention Fios home internet.", "Jan 7, 2027", "Provider page"),
             ("Breezeline", "Says certain monthly rates will increase starting in January 2027. Its help page gives no amounts and points customers to the billing section of My Account.", "Jan 2027", "Provider page (no amounts)"),
             ("Xfinity", "Says some prices have increased, starting in December 2026, without amounts on its public page. Reported amounts from December 11, 2026: TV packages up $4 to $6 (TV Core $65 to $70), Xfinity Voice Premier $40 to $45, and each TV Box $14 to $16. Internet plan prices are not on the reported list.", "Dec 11, 2026", "Provider page (no amounts); amounts reported (Cord Cutters News, CableTV.com)"),
             ("Spectrum", "$10 a month on legacy Flagship, Ultra and Gig internet plans; $4 on legacy TV Essentials ($31 to $35). Current plans not affected.", "June to July 2026", "Provider confirmed, per Cord Cutters News"),
             ("AT&T", "$5 a month on home internet plans; customers who joined within the past year and Access from AT&T customers reported as not affected.", "Dec 1, 2025", "Reported (Android Authority)"),
             ("AT&T", "$5 a month on AT&T Internet Air plans activated before October 2025.", "Sep 28, 2026", "Provider page"),
             ("AT&T", "$5 a month on most AT&T Internet plans activated before June 2024, over one to three bill periods. Current AT&T Fiber and Internet Air plans excluded.", "Dec 1, 2026", "Provider page"),
             ("AT&T", "New fiber tiers ($50 entry, or $35 with bundle discounts); 1 Gig $80 alone or $60 with wireless; 5 Gig $140 to $125.", "June 7, 2026", "Reported by Broadband Breakfast and HighSpeedInternet.com"),
             ("AT&T", "Another $5 a month on AT&T Fiber and AT&T Internet plans activated June 9, 2024 to July 19, 2025; AT&T Internet with Access from AT&T at $15 goes up $5.", "Aug 16, 2026", "Provider page"),
             ("Cox", "$5 a month on 500 Mbps and 1 Gig plans (sources disagree on exact tiers). California regulators approved the Charter-Cox merger on August 13, 2026, and the combined company is reported to be moving Cox areas to Spectrum branding, pricing and packaging; existing promotions reported as honored.", "Early 2026", "Reported"),
             ("Verizon Wireless", "Regulatory Charge $0.21 to $0.26 per voice line. We found no confirmed Fios internet increase in 2026.", "Nov 1, 2026", "Provider page"),
             ("Starlink", "Plan prices rose in June 2026; kit rental fee added and reported removed; area-based pricing.", "June to July 2026", "Reported"),
             ("Starlink", "Area-based pricing widened: Residential customers in at least eight states told their rate rises 10% to 20%, for example one customer reported Residential Max going from $130 to $156. New customers in some cities, such as Boston, San Francisco and New York, were reportedly offered lower prices. Starlink has not announced the change in a press release or blog post; it has explained area-based pricing in customer notices and on a support page.", "Late Oct to Nov 2026", "Reported (ModemGuides, TechSpot, citing PCMag)"),
             ("CenturyLink", "Voice feature charges raised by up to $2 in Utah from March 1, 2026 (other states may vary).", "2026", "State filing")]
    body = (author.box("January 1, 2027") + short("In 2026 the clearest confirmed increases were Spectrum's $10 on legacy internet plans and AT&T's $5 on Fiber and Internet, the latest on most AT&T Internet plans activated before June 2024, from December 1, 2026 (phased in over one to three bills). Xfinity's December 11 changes, as reported, covered TV, voice and TV boxes, not internet plan prices. Starlink raised some area prices 10% to 20% (reported). For January 2027, Verizon is raising 11 older mobile plans by $1 or $5 a line from January 7, and Breezeline says some rates rise. We label confirmed and reported changes.")
            + "<h2>Provider-by-provider tracker</h2>"
            + tbl(["Provider", "What changed", "When", "How we know"], [(f"<b>{esc(w)}</b>", esc(x), esc(y), esc(z)) for w, x, y, z in trows])
            + warn("How to read this table", "Provider page means the provider states it. Reported means a news or review site reports it. Amounts vary by plan and area, and your bill is the final word.")
            + '<div class="call tip"><b>Price went up? Call before you pay it.</b> Step-by-step call scripts: <a href="/save/xfinity-retention-department">Xfinity</a> · <a href="/save/spectrum-retention-department">Spectrum</a> · <a href="/save/att-retention-department">AT&amp;T</a>. Not sure which line rose? <a href="/guides/why-internet-bill-went-up">Why your bill went up</a> · <a href="/tools/promo-end-reminder">Get a promo-end reminder</a>. Leaving? Cancel guides: <a href="/guides/how-to-cancel-frontier">Frontier</a> · <a href="/guides/how-to-cancel-verizon-fios">Verizon Fios</a> · <a href="/guides/how-to-cancel-cox">Cox</a> · <a href="/guides/how-to-cancel-optimum">Optimum</a> · <a href="/guides/how-to-cancel-centurylink">CenturyLink</a> · <a href="/bills/centurylink-bill-went-up">CenturyLink price increase</a> · <a href="/save/lower-optimum-bill">Lower your Optimum bill</a> · <a href="/save/lower-verizon-fios-bill">Lower your Verizon Fios bill</a> · <a href="/save/lower-centurylink-bill">Lower your CenturyLink bill</a> · <a href="/save/lower-starlink-bill">Lower your Starlink bill</a> · <a href="/guides/how-to-cancel-t-mobile-home-internet">Cancel T-Mobile Home Internet</a>. <a href="/bills/starlink-bill-went-up">Starlink price increase</a>. You may not need to switch.</div>'
            + "<h2>What to do when your provider raises prices</h2>" + steps(["Find the notice on your bill and write down the amount and the date it starts.",
                "Check whether a newer plan from the same provider costs less than your current one.", "Call retention before the increase takes effect and ask for a credit or a current-plan rate.",
                "Compare other providers at your ZIP code, including the price after any promotion."])
            + '<p>Individual provider pages: ' + " · ".join(a("/bills/" + d["slug"], d["name"]) for d in WENT.values()) + " · " + a("/bills/optimum-bill-went-up", "Optimum") + " · " + a("/bills/t-mobile-bill-went-up", "T-Mobile") + " · " + a("/bills/mediacom-bill-went-up", "Mediacom") + " · " + a("/save/lower-mediacom-bill", "Lower your Mediacom bill") + "</p>"
            + f"<p class=\"note\">We re-check this page monthly. Last checked January 1, 2027.</p>"
            + BB.call_cta("internet") + src([("Xfinity: price changes", "https://www.xfinity.com/pricechanges/"), ("Cord Cutters News: Spectrum $10 increase", "https://cordcuttersnews.com/another-big-price-hike-is-coming-to-spectrum-customers/"),
                                           ("AT&T: details about your internet price change", "https://www.att.com/support/article/u-verse-high-speed-internet/KM1260426/"), ("HighSpeedInternet.com: AT&T changes fiber prices", "https://highspeedinternet.com/resources/att-changes-fiber-prices"),
                                           ("Android Authority: AT&T price hike, August 2026", "https://www.androidauthority.com/att-price-hike-august-2026-3689162/"), ("CableTV.com: Cox-Spectrum merger", "https://www.cabletv.com/news/cox-spectrum-merger-will-price-increase"),
                                           ("Verizon: about taxes, fees and mobile surcharges", "https://www.verizon.com/support/surcharges"), ("The Next Web: Starlink price changes", "https://thenextweb.com/news/starlink-price-increase-standby-mode-roam-residential"),
                                           ("Utah PSC: CenturyLink voice feature notice, 2026", "https://pscdocs.utah.gov/telecom/26docs/26049P02/343967Att1CstmrNtc2-19-2026.pdf"),
                                           ("Cord Cutters News: Xfinity raises TV, voice and equipment prices Dec 11 (Nov 24, 2026)", "https://cordcuttersnews.com/comcast-raises-xfinity-prices-including-broadcast-tv-fees-of-over-42-a-month-for-local-abc-cbs-fox-and-nbc-in-some-areas/"),
                                           ("ModemGuides: Starlink dynamic pricing (Nov 11, 2026)", "https://www.modemguides.com/blogs/modemguides-blog/starlink-dynamic-pricing"),
                                           ("TechSpot: Starlink expands surge-style pricing", "https://techspot.com/news/114484-starlink-expands-surge-style-pricing-nationwide-increases-up.html"),
                                           ("CableTV.com: Xfinity price increase December 2026 (Dec 1, 2026)", "https://www.cabletv.com/news/xfinity-price-increase-december-2026"),
                                           ("Verizon: price adjustments for select mobile phone plans (Jan 7, 2027)", "https://www.verizon.com/support/legacy-plan-price-adjustments-faqs/"),
                                           ("Breezeline: understanding the January 2027 rate adjustment", "https://help.breezeline.com/article/understanding-the-january-2027-rate-adjustment-38038"),
                                           ("Broadband Breakfast: CPUC approves Charter-Cox merger (Aug 13, 2026)", "https://broadbandbreakfast.com/cpuc-approves-34-5-billion-charter-cox-merger/"),
                                           ("Light Reading: California PUC approves Charter-Cox merger with conditions (Aug 14, 2026)", "https://www.lightreading.com/cable-technology/california-puc-stamps-charter-cox-merger-with-conditions")], "January 1, 2027"))
    p = "/guides/internet-price-increases-2026"
    save(p, page(p, "Internet Price Increases 2026-2027: Xfinity, AT&T, Verizon", "2026 internet price increases: Spectrum $10, AT&T $5, Xfinity Dec 11, Starlink up to 20% (reported), plus January 2027 changes. Checked Jan 1, 2027.",
         "Internet price increases in 2026 and early 2027", "A provider-by-provider tracker, with confirmed and reported changes labeled.", body,
         faqs([("Which internet provider raised prices the most in 2026?", "It depends on the plan. Spectrum's $10 on legacy plans is the largest confirmed monthly internet increase we found among the big providers. Starlink rate rises of 10% to 20% in some areas (reported) can be larger in dollars on its pricier plans."),
               ("Did Xfinity raise prices in December 2026?", "Yes for some services. Xfinity says some prices have increased, starting in December 2026, without listing amounts on its public page. Cord Cutters News and CableTV.com report TV package, Voice Premier and TV Box increases from December 11, 2026; internet plan prices are not on the reported list."),
               ("Are internet prices going up in January 2027?", "We found two January 2027 changes so far. Verizon is raising 11 older mobile phone plans by $1 or $5 a line from the January 7, 2027 bill cycle (mobile, not Fios internet), and Breezeline says certain monthly rates increase in January 2027 without listing amounts. We found no announced January 2027 internet increase from Spectrum, Xfinity, AT&T or Cox."),
               ("How often is this tracker updated?", "Monthly. The last check was January 1, 2027.")]),
         [("Home", SITE + "/"), ("Guides", SITE + "/guides"), ("Internet price increases 2026", SITE + p)], ["Pillar, refreshed monthly", "Sources listed"], date="2027-01-01", checked="January 1, 2027"))

    # --- average internet bill
    body = (author.box("January 1, 2027") + short("Studies from 2025 and 2026 put the average US internet plan price between about $63 and $81 a month, depending on how it is measured. If you pay much more than that for a typical plan, check for fees, expired promotions or paying for more speed than you use.")
            + "<h2>What different studies found</h2>"
            + tbl(["Source", "Figure", "What it measures"], [
                ("BroadbandNow (Apr 2026)", "$81.16/mo", "Average across active internet-only plans from 2,100+ providers; $65.43 in New Jersey to $109.88 in Alaska"),
                ("BroadbandNow guide (updated Dec 2026)", "$75/mo", "Average base rate, not counting equipment, installation or other fees; costs range from $40 to $100"),
                ("Reviews.org (Nov 2026)", "$62.72/mo", "Average of current provider rates across cable, fiber, DSL, satellite and 5G; down 8% from $68.36 in 2025"),
                ("CNET (cited by Mint Mobile)", "$78/mo", "Analysis of 150 plans from the biggest providers"),
                ("USTelecom index (via NerdWallet, 2025)", "$69.33 and $97.34", "Most popular plans (100 to 940 Mbps), and the highest-speed (940 Mbps to 1 Gbps) plans"),
                ("doxo (2025 report)", "$121/mo median", "Cable and internet combined among households that pay for either")])
            + warn("Why the numbers differ", "Some figures are advertised plan prices, some include TV, and some are what households actually pay. None of them includes your exact fees, so use them as a range, not a target.")
            + "<h2>Is your internet bill too high?</h2>" + steps(["Find your plan price and speed, and the number of people and devices at home.",
                "Add every fee line: equipment, Wi-Fi, TV fees, add-ons, taxes.", "Compare the total with the range above and with new-customer prices at your ZIP code.",
                "If you pay for 1 Gig but mostly stream and browse, a mid-tier plan is often enough. Run a speed test to see what you get.", "If your total is well above, call and ask for a better rate or compare providers."])
            + '<p><a href="/speed-test">Run a speed test</a> · <a href="/guides/how-much-internet-speed-do-you-need">How much speed you need</a> · <a href="/fees">Hidden fees explained</a> · <a href="/guides/why-internet-bill-went-up">Why bills go up</a></p>'
            + BB.call_cta("internet") + src([("BroadbandNow: The cost of staying connected in 2026", "https://broadbandnow.com/research/home-internet-costs-by-state"),
                                           ("Benton Institute summary of the BroadbandNow report", "https://www.benton.org/headlines/cost-staying-connected-2026"),
                                           ("BroadbandNow: home internet cost in 2026 (updated Dec 23, 2026)", "https://broadbandnow.com/guides/home-internet-cost-2026"),
                                           ("Reviews.org: state of consumer media spending 2026 (Nov 2026)", "https://www.reviews.org/internet-service/cost-of-internet-streaming-and-cell-phone-bills/"),
                                           ("Mint Mobile: how much is internet per month (CNET figure)", "https://www.mintmobile.com/blog/how-much-is-internet-per-month/"),
                                           ("NerdWallet: how much is internet per month (USTelecom index)", "https://www.nerdwallet.com/blog/utilities/understanding-difference-dsl-cable-fiberoptic-internet-service/"),
                                           ("Fox 5 Atlanta: doxoINSIGHTS cable and internet report", "https://www.fox5atlanta.com/news/cable-internet-costs-2025-report")], "January 1, 2027"))
    p = "/guides/average-internet-bill"
    save(p, page(p, "Average Internet Bill 2027: Plans Run $63 to $81 a Month", "Average internet bill? 2025-2026 studies put typical plan prices at $63 to $81 a month before fees. Why they differ and how to check yours. Checked Jan 1, 2027.",
         "Average internet bill in 2027: is yours too high?", "What studies say people pay each month, why the numbers differ, and a quick check for your own bill.", body,
         faqs([("What is the average internet bill in 2026?", "BroadbandNow put the average plan at $81.16 a month in April 2026, and its December 2026 guide gives $75 in base rates. Reviews.org put it at $62.72 in November 2026. Other sources give about $69 to $78 depending on how they measure."),
               ("What is a normal internet bill with fees?", "Expect the plan price plus equipment, taxes and recovery fees. The total can run noticeably above the advertised price."),
               ("How much should I pay for internet?", "The studies above put typical plan prices at about $63 to $81 a month before fees, and gigabit plans cost more. If your plan price alone is well above that for the speed you have, it is worth a closer look. Add up the plan price and every fee line, then compare with what new customers pay (often promotional prices) at your ZIP code. If your bill rose recently, see why internet bills go up."),
               ("Which state has the cheapest internet?", "BroadbandNow found the lowest average in New Jersey at $65.43 a month and the highest in Alaska at $109.88.")]),
         [("Home", SITE + "/"), ("Guides", SITE + "/guides"), ("Average internet bill", SITE + p)], ["Pillar guide", "Sources listed"], date="2027-01-01", checked="January 1, 2027"))

    # --- promo ended
    body = (author.box(CHECKED) + short("When an internet promotion ends, the price moves to the standard rate, reported at about $10 to $55 a month more depending on provider. Before it ends, check the date, price what new customers pay, and ask for a new promotion or a current plan with a price guarantee. If your provider will not match, compare other providers at your address.")
            + "<h2>What happens when a promo ends</h2><p>Promotional pricing is a discount for a set period, commonly 12 months. Afterwards the plan moves to the standard rate. Reviewers report Xfinity bills can rise by roughly $20 to $55 a month at that point. A price guarantee, such as Xfinity's 5-year guarantee, locks the base internet rate, but Xfinity says taxes, fees and equipment charges may still change.</p>"
            + "<h2>What to do, in order</h2>" + steps(["Find your end date in the provider app or on your bill. Set a reminder 30 to 60 days before.",
                "Look up what new customers pay for your speed at your ZIP code, and screenshot the plan and price.",
                "Call and ask for the retention team. Say what you pay, what new customers pay, and the price you want.",
                "Ask for a new promotion, or a move to a current plan with a price guarantee. Get the price, start date and length in writing.",
                "Check Auto Pay, paperless and bundle credits. Together they are often $10 or more a month.",
                "If the answer is no, compare other providers. Count the price after their promotion too."])
            + "<h2>How much more will I pay when my promo ends?</h2>" + tbl(["Provider", "What is reported", "Source"], [
                ("Xfinity", "About $20 to $55 a month more when a 12-month promotion ends.", "Reported (HighSpeedInternet.com)"),
                ("Frontier", "Prices rise when the price lock ends: 3 years on Fiber 200, 4 on Fiber 500, 5 on Fiber 1 Gig. The lock does not cover equipment fees and is lost if you change your plan.", "Reported (HighSpeedInternet.com)"),
                ("Cox", "About $10 to $20 a month more after a two-year price lock.", "Reported (Reviews.org)"),
                ("Any provider", "A bundle or Auto Pay credit ends if you drop the qualifying service, and the bill rises by that amount.", "General")])
            + '<p class="note">Amounts vary by plan and area. Your promotion end date and standard rate are on your bill or in the provider app.</p>'
            + '<p><b>You may not need to switch.</b> If the standard rate is acceptable, or one call gets it close to your old price, staying put is a fine result.</p>'
            + BB.SCRIPT
            + '<h2>Provider-specific plans</h2><p>' + " · ".join(a("/save/" + d["slug"], f"Lower your {d['name']} bill") for d in SAVE.values()) + '</p>'
            + '<p><a href="/guides/internet-price-increases-2026">2026 price increases</a> · <a href="/fees">Hidden fees explained</a> · <a href="/compare">Compare providers</a></p>'
            + '<p>Bill already higher? Why it went up: <a href="/bills/xfinity-bill-went-up">Xfinity</a> · <a href="/bills/spectrum-bill-went-up">Spectrum</a> · <a href="/bills/cox-bill-went-up">Cox</a> · <a href="/bills/frontier-bill-went-up">Frontier</a> · <a href="/bills/centurylink-bill-went-up">CenturyLink</a> · <a href="/guides/why-internet-bill-went-up">all providers</a></p>'
            + BB.call_cta("internet") + src([("Xfinity: price changes", "https://www.xfinity.com/pricechanges/"), ("HighSpeedInternet.com: what you actually pay for Xfinity", "https://highspeedinternet.com/resources/xfinity-real-costs"),
                                           ("HighSpeedInternet.com: how much will Xfinity cost after a year", "https://www.highspeedinternet.com/resources/xfinity-cost-after-one-year"),
                                           ("HighSpeedInternet.com: what you actually pay for Frontier", "https://www.highspeedinternet.com/resources/frontier-real-costs"),
                                           ("Reviews.org: Cox hidden costs", "https://www.reviews.org/internet-service/cox-hidden-costs/")]))
    p = "/guides/internet-promo-ended"
    save(p, page(p, "Internet Promo Ended? How Much More You'll Pay (2026)", "Internet promo ended? Reported rises: Xfinity $20 to $55, Cox $10 to $20 a month, when Frontier price locks end, and what bundle credits cover.",
         "What to do when your internet promo ends", "Why the price jumps, and what to do before and after.", body,
         faqs([("How much more will I pay when my internet promo ends?", "Reviewers report about $20 to $55 a month more for Xfinity. Frontier price locks run 3 to 5 years and Cox adds about $10 to $20 after two years, as reported. Other providers vary, so check the standard rate on your bill."),
               ("My Cox promo rate ended. How much more will I pay?", "Reviews.org reports that Cox internet plans typically go up $10 to $20 a month after their two-year price lock, depending on the plan. Your new rate is on your Cox bill."),
               ("Do bundle credits end when my promo ends?", "A bundle or Auto Pay credit ends if you stop using the qualifying service. Check your bill for the credit line and its end date."),
               ("What happens when my internet promotion ends?", "The plan moves to the provider's standard rate. Reviewers report increases of about $20 to $55 a month for Xfinity after a 12-month promotion."),
               ("Can I get a new promotion as an existing customer?", "Often, if you ask the retention team and have a competitor's price in hand. Offers vary."),
               ("Does a price guarantee cover fees?", "No. Xfinity says taxes, fees and equipment charges may change during and after a promotional period or contract term.")]),
         [("Home", SITE + "/"), ("Guides", SITE + "/guides"), ("Internet promo ended", SITE + p)], ["Lower my bill", "Sources listed"]))

    # --- /guides hub (replaces the old hub; lists existing + new)
    old = [("how-to-lower-your-internet-bill", "How to lower your internet bill", "Practical ways to cut what you pay."),
           ("fiber-vs-cable-internet", "Fiber vs cable internet", "Speed, price and reliability compared."),
           ("how-much-internet-speed-do-you-need", "How much internet speed do you need?", "Match speed to your household."),
           ("internet-for-streaming-and-gaming", "Internet for streaming and gaming", "What each activity needs."),
           ("satellite-internet-guide", "Satellite internet guide", "When satellite makes sense.")]
    new = [("why-internet-bill-went-up", "Why did my internet bill go up?", "Nine common reasons."),
           ("internet-price-increases-2026", "Internet price increases in 2026", "Provider-by-provider tracker."),
           ("average-internet-bill", "Average internet bill 2027", "Is yours too high?"),
           ("internet-promo-ended", "When your internet promo ends", "Six steps to keep your price down.")]
    cards = lambda L: '<div class="grid">' + "".join(f'<a class="card" href="/guides/{s}"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for s, t, d in L) + "</div>"
    body = (author.box(CHECKED) + short("Plain-language guides on why bills go up, what each fee means, how to lower what you pay, and how to pick the right internet.")
            + "<h2>Lower your bill</h2>" + cards(new + old[:1]) + "<h2>Pick the right internet</h2>" + cards(old[1:])
            + '<p><a href="/fees">Hidden fees explained</a> · <a href="/bills">Provider bill guides</a> · <a href="/speed-test">Speed test</a></p>')
    save("/guides", page("/guides", "Internet and Bill Guides | YourBillCheck", "Guides on why internet bills go up, hidden fees, price increases, lowering your bill, and choosing the right internet.",
         "Internet and bill guides", "Plain-language guides to help you pay less and pick the right internet.", body, None,
         [("Home", SITE + "/"), ("Guides", SITE + "/guides")], ["Guides"]))

# ---------------------------------------------------------------- 4. /fees pillar
def build_fees_hub(save):
    F = BE.FEES
    rows = [("Broadcast TV fee", "TV package", "Carrying local channels. Provider-set, not a tax.", "Only by changing TV service", "broadcast-tv-fee"),
            ("Regional sports fee", "TV package", "Regional sports channels in your package.", "By dropping the sports package", "regional-sports-fee"),
            ("Modem and router rental", "Internet", "Monthly rental of the gateway or router.", "Often, with your own device", "modem-router-rental-fee"),
            ("Spectrum Wi-Fi fee", "Spectrum", "Spectrum's Wi-Fi router, reported $5 to $10/mo.", "Yes, with your own router", "spectrum-wifi-fee"),
            ("Xfinity data overage", "Xfinity legacy plans", "$10 per 50 GB over 1.2 TB, maximum $100/mo.", "Yes, with unlimited data", "xfinity-data-overage"),
            ("Data overage (all providers)", "Capped plans", "Charges for going over a data allowance.", "Usually", "data-overage-fee"),
            ("Verizon administrative and telco recovery charge", "Verizon Wireless", "Per-line provider charge, not a tax.", "Only by removing lines", "verizon-administrative-charge"),
            ("Recovery and regulatory fees", "Wireless and others", "Provider-set recovery charges outside the plan price.", "Rarely", "recovery-and-regulatory-fees"),
            ("Installation and activation", "New service", "One-time setup charges.", "Often waived", "installation-and-activation-fee"),
            ("Unreturned equipment", "After cancelling", "Charged if rented gear is not returned on time.", "Yes, by returning it", "unreturned-equipment-fee")]
    extra = [("Late payment fee", "Charged when a payment arrives after the due date. Amounts vary by provider; check your provider's fee schedule.", "Yes, with Auto Pay or a reminder"),
             ("Paper bill fee", "Some providers charge or withhold a discount for paper billing.", "Yes, go paperless")]
    body = (author.box(CHECKED) + short("Most surprise charges on an internet or TV bill are provider fees, not taxes: TV broadcast and sports fees, equipment and Wi-Fi rental, recovery fees, data overages, and one-time setup or non-return charges. Many can be avoided or negotiated, and a few cannot.")
            + "<h2>The complete list</h2>"
            + tbl(["Fee", "Applies to", "What it is", "Can you avoid it?"], [(f'<a href="/fees/{s}"><b>{esc(n)}</b></a>', esc(ap), esc(w), esc(av)) for n, ap, w, av, s in rows]
                  + [(f"<b>{esc(n)}</b>", "Varies", esc(w), esc(av)) for n, w, av in extra])
            + "<h2>Fees by provider</h2><p>Provider-specific breakdowns: " + " · ".join(a("/bills/" + k, n) for k, n in [("xfinity", "Xfinity"), ("spectrum", "Spectrum"), ("att", "AT&T"), ("verizon", "Verizon"), ("cox", "Cox"), ("optimum", "Optimum"), ("frontier", "Frontier"), ("centurylink", "CenturyLink")]) + ".</p>"
            + "<h2>How to check your own bill</h2>" + steps(["Put your last bill next to the plan price you were quoted.", "Circle every line that is not the plan price or a tax.",
                "Look each one up above. Note whether it is avoidable.", "Call and ask about each avoidable line, using our <a href=\"/bills\">call script</a>."])
            + '<p><a href="/guides/why-internet-bill-went-up">Why did my bill go up?</a> · <a href="/guides/internet-price-increases-2026">2026 price increases</a></p>'
            + BE.cta()
            + BE.srcs([("Xfinity: most common taxes, fees and surcharges", "https://www.xfinity.com/support/articles/most-common-taxes-fees-surcharges-on-your-bill"),
                       ("Xfinity: data usage and overage charges", "https://www.xfinity.com/support/internet/data-usage-exceed-usage"),
                       ("BroadbandNow: Spectrum Internet deals (Wi-Fi fee and own router)", "https://broadbandnow.com/Spectrum-Internet-deals"),
                       ("Verizon: about taxes, fees and mobile surcharges", "https://www.verizon.com/support/surcharges")], CHECKED))
    save("/fees", page("/fees", "Internet Bill Fees Explained: Common Extra Charges", "What each extra charge on an internet or TV bill means (equipment, Wi-Fi, broadcast TV, recovery fees, overages) and which ones you may be able to avoid.",
         "Internet bill fees explained", "What each extra charge on your bill is, which providers we have seen charge it and which you can avoid.", body,
         faqs([("What are hidden fees on an internet bill?", "Charges outside the advertised plan price: equipment and Wi-Fi rental, TV broadcast and sports fees, recovery fees, data overages, and one-time setup or non-return charges."),
               ("Which internet bill fees can I avoid?", "Equipment rental, Wi-Fi fees, overages, installation and unreturned-equipment charges are usually avoidable. TV broadcast and sports fees go away only with a different TV setup."),
               ("How do I spot hidden broadcast or regional sports fees in a TV and internet bundle quote?", "Ask for an itemized, all-in monthly price in writing and compare it with the advertised price. Any line that is not the plan price or a government tax or surcharge, such as a broadcast TV, regional sports or equipment charge, is a provider fee. The provider sets it, not the government, so count it in your real monthly price. Our broadcast TV fee guide explains the most common one."),
               ("Are these fees taxes?", "No. Verizon, for example, says its Administrative and Telco Recovery Charge is not a governmental tax or a government-imposed fee.")]),
         [("Home", SITE + "/"), ("Fees", SITE + "/fees")], ["Pillar guide", "Sources listed"]))

def build(save):
    BE.build_fees(save)
    build_fees_hub(save)
    build_went(save)
    build_save(save)
    build_guides(save)
