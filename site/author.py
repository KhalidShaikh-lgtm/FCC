"""Author identity used on guides (E-E-A-T). Facts here were confirmed by the author."""
import html
esc = lambda s: html.escape(str(s), quote=True)
SITE = "https://yourbillcheck.com"

NAME = "Khalid Shaikh"
TITLE = "Head of Business Development, YourBillCheck"
PATH = "/authors/khalid-shaikh"
LINKEDIN = "https://www.linkedin.com/in/khalid-shaikh-73826627/"
PHOTO = ""  # set to "/khalid.jpg" once a headshot is uploaded; initials badge is shown until then
BIO = ("Khalid leads a team that helps thousands of US households a month compare and switch home internet, TV and phone service. "
       "He works in US telecom sales and compliance, including FCC and TCPA rules, and works on YourBillCheck to show people what they actually pay and where they are overpaying.")

PERSON = {"@type": "Person", "name": NAME, "jobTitle": "Head of Business Development", "url": SITE + PATH,
          "sameAs": [LINKEDIN], "worksFor": {"@type": "Organization", "name": "YourBillCheck", "url": SITE}}

CSS = ('<style>.auth{display:flex;gap:14px;align-items:center;border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:0 0 26px;max-width:760px;background:#fff}'
       '.auth .av{width:52px;height:52px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--mint);color:#fff;font:800 20px var(--fd);object-fit:cover}'
       '.auth b{font:700 16px var(--fd)}.auth span{display:block;font-size:14px;color:var(--muted)}.auth a{font-size:14px}</style>')

def avatar(size=52):
    if PHOTO:
        return f'<img class="av" src="{PHOTO}" width="{size}" height="{size}" alt="{esc(NAME)}">'
    return '<span class="av" aria-hidden="true">KS</span>'

BYL_CSS = ('<style>.byl{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;margin:0 0 22px;font-size:14px;color:var(--muted)}'
           '.byl .av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--mint);color:#fff;font:800 11px var(--fd);object-fit:cover}'
           '.byl b{color:var(--ink)}.byl a{font-weight:600}</style>')

def box(checked):
    av = (f'<img class="av" src="{PHOTO}" width="28" height="28" alt="">' if PHOTO else '<span class="av" aria-hidden="true">KS</span>')
    return (BYL_CSS + f'<p class="byl">{av}<span>By <b><a href="{PATH}">{esc(NAME)}</a></b>, Head of Business Development</span>'
            f'<span>· Checked {esc(checked)}</span><span>· <a href="{LINKEDIN}" rel="noopener me" target="_blank">LinkedIn</a></span></p>')

def build(save, shell):
    body = (CSS + f'<div class="auth">{avatar()}<div><b>{esc(NAME)}</b><span>{esc(TITLE)}</span>'
            f'<a href="{LINKEDIN}" rel="noopener me" target="_blank">LinkedIn profile</a></div></div>'
            f"<h2>About Khalid</h2><p>{esc(BIO)}</p>"
            "<h2>What Khalid writes and reviews</h2><p>Khalid writes and reviews our bill guides: why bills go up, what each fee means, and how to get a lower rate. "
            'Each guide lists its sources and the date it was checked. Read <a href="/methodology">how we get our data</a> and our <a href="/editorial-policy">editorial policy</a>.</p>'
            '<ul><li><a href="/bills">Why is my internet bill so high?</a></li><li><a href="/bills/xfinity">Xfinity bill guide</a></li>'
            '<li><a href="/bills/spectrum">Spectrum bill guide</a></li><li><a href="/bills/att">AT&amp;T bill guide</a></li></ul>'
            "<h2>Who runs YourBillCheck</h2><p><b><a href=\"https://www.linkedin.com/in/vivek-budhiraja-47520847\" rel=\"noopener me\" target=\"_blank\">Vivek Budhiraja</a></b>, Founder. <b>Khalid Shaikh</b>, Head of Business Development. See <a href=\"/about\">About YourBillCheck</a>.</p>"
            "<h2>Independence</h2><p>YourBillCheck may earn a commission when you switch through us, at no cost to you. That never changes what a guide says about a provider. "
            '<a href="/about">How we make money</a>.</p>')
    ld = [dict(PERSON, **{"@type": "Person", "description": BIO})]
    save(PATH, shell(PATH, f"{NAME}, {TITLE}", f"{NAME} is Head of Business Development at YourBillCheck and writes its internet bill guides. " + BIO[:90],
                     NAME, esc(TITLE), body, None,
                     [("Home", SITE + "/"), ("Authors", SITE + "/about"), (NAME, SITE + PATH)], ["Author"],
                     jsonld_extra=ld, date="2026-11-24", checked="November 24, 2026"))


EDIT_PATH = "/editorial-policy"
def build_editorial(save, shell):
    body = ('<h2>Who writes our guides</h2><p>Guides are published under <a href="' + PATH + '">Khalid Shaikh</a>, Head of Business Development. '
            'Drafts are prepared with the help of AI writing tools. Before a page goes live, every price, fee, date and phone number on it is checked against the source listed at the bottom of the page. '
            'Anything we cannot source is removed. We would rather say "we could not find a published amount" than guess.</p>'
            '<h2>What our labels mean</h2><ul>'
            '<li><b>Confirmed</b> or a linked provider page: the provider published it (price-change page, broadband label, press release or support article).</li>'
            '<li><b>Reported</b>: a news outlet or reviewer reported it. We link the article.</li>'
            '<li><b>Customer report</b>: a real customer posted it in a public forum or community. We link the post. These are examples, not official prices.</li>'
            '<li><b>Our search</b>: we looked for a provider announcement on the date shown and did not find one.</li>'
            '<li><b>Reader reports</b>: amounts readers send us through the report form. We publish only combined totals per provider and month, never names or account details.</li></ul>'
            '<h2>Checked dates and corrections</h2><p>Each page shows the date its facts were last checked. Prices and fees change often, so we re-check our bill pages every month. '
            'If you spot an error, call <a href="tel:+18884915666">(888) 491-5666</a> or write to us at 4550 W Buckingham Rd, Garland, TX 75042 and we will correct it and update the checked date.</p>'
            '<h2>How we make money, and what that does not change</h2><p>YourBillCheck is an independent comparison and sales service. We are not affiliated with, endorsed by, or sponsored by any provider. '
            'The phone number on our pages, (888) 491-5666, is our own comparison line. It is not the customer service line of Xfinity, Spectrum, AT&amp;T or any other provider; '
            'each provider\'s official support numbers are listed on our <a href="/providers">provider support pages</a>. '
            'If you switch through us we may earn a commission, at no cost to you. A commission never changes what a guide says, and every bill guide includes an honest section on lowering your bill with your current provider if you would rather not switch.</p>'
            '<h2>What we will not do</h2><ul><li>Invent prices, fees, discounts or success rates.</li><li>Publish fake reviews or testimonials.</li>'
            '<li>Pretend to be a provider or its support team.</li><li>Rank providers by who pays us. See <a href="/methodology">how we get our data</a>.</li></ul>')
    save(EDIT_PATH, shell(EDIT_PATH, "Editorial Policy: How We Write and Check Our Guides | YourBillCheck",
                          "How YourBillCheck researches, sources and fact-checks its internet bill guides, what our labels mean, how we fix errors and how we make money.",
                          "Editorial policy", "How we research, source and check every bill guide, and how we make money.", body, None,
                          [("Home", SITE + "/"), ("Editorial policy", SITE + EDIT_PATH)], ["Editorial policy"], date="2026-11-29", checked="November 29, 2026"))
