import chrome
import html, json, re
SITE = "https://yourbillcheck.com"
esc = lambda s: html.escape(str(s), quote=True)

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">')

CSS = """
:root{--ink:#0f2233;--bg:#fff;--mint:#0a8f6a;--mint-d:#077454;--mint-soft:#eef7f3;--marker:#ffd84d;--line:#e3e8ee;--muted:#58697a;--soft:#f6f8fa;--danger:#b3261e;--amber:#d98a00;--blue:#2563eb;
--fd:"Bricolage Grotesque","Segoe UI",system-ui,sans-serif;--fb:"Figtree","Segoe UI",system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:#fff;color:var(--ink);font:400 17px/1.6 var(--fb);-webkit-font-smoothing:antialiased}
a{color:var(--mint-d)}h1,h2,h3{font-family:var(--fd);line-height:1.12;letter-spacing:-.02em;margin:0;text-wrap:balance}
.wrap{max-width:1040px;margin:0 auto;padding:0 20px}
.top{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:62px;gap:12px}
.logo{display:flex;align-items:center;gap:10px;font:800 19px var(--fd);color:var(--ink);text-decoration:none}
.logo i{width:30px;height:30px;border-radius:8px;background:var(--mint);color:#fff;display:grid;place-items:center;font:800 16px var(--fd);font-style:normal}
.pill{font:600 13px var(--fb);border:1px solid var(--line);border-radius:99px;padding:5px 12px;color:var(--muted);background:#fff;white-space:nowrap}
.pill:before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--mint);margin-right:7px}
.bar{background:#fff;border-bottom:1px solid var(--line)}
.bar .wrap{display:flex;gap:4px 22px;flex-wrap:wrap;justify-content:center;padding:10px 20px;font:600 14px var(--fb)}
.bar a{color:var(--ink);text-decoration:none;padding:2px 0;border-bottom:2px solid transparent}
.bar a:hover,.bar a.on{color:var(--mint-d);border-color:var(--mint)}
.hero{background:linear-gradient(180deg,var(--mint-soft),#fff);border-bottom:1px solid var(--line);padding:34px 0 34px}
.crumbs{font:500 13px var(--fb);color:var(--muted);margin:0 0 14px}.crumbs a{color:var(--muted);text-decoration:none}.crumbs a:hover{color:var(--mint-d);text-decoration:underline}
.hero h1{font-size:clamp(2rem,4.6vw,3.3rem);font-weight:800;max-width:820px}
.hero .lead{font-size:19px;color:var(--muted);max-width:720px;margin:14px 0 0}
.mark{background:linear-gradient(transparent 58%,var(--marker) 58% 92%,transparent 92%)}
.meta{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}
.chip{font:600 12.5px var(--fb);background:#fff;border:1px solid var(--line);border-radius:99px;padding:4px 11px;color:var(--muted)}
main{padding:34px 0 10px}
main h2{font-size:clamp(1.5rem,2.6vw,2rem);font-weight:800;margin:44px 0 14px}main h2:first-child{margin-top:0}
main h3{font-size:1.18rem;font-weight:700;margin:26px 0 8px}
main p{margin:0 0 14px;max-width:760px;overflow-wrap:anywhere}main ul,main ol{max-width:760px;padding-left:22px}main li{margin:6px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:18px 0}
.card{display:block;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;text-decoration:none;color:var(--ink);box-shadow:0 1px 2px rgba(15,34,51,.04);transition:.15s}
a.card:hover{border-color:var(--mint);box-shadow:0 12px 28px -14px rgba(10,143,106,.45);transform:translateY(-2px)}
.card b{display:block;font:700 17px var(--fd);margin-bottom:4px;color:var(--ink)}.card span{font-size:14.5px;color:var(--muted);display:block;line-height:1.45}
.card .ic{font-size:26px;margin-bottom:8px;display:block}
table{width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--line);border-radius:12px;overflow:hidden;margin:14px 0 20px;font-size:15.5px}
th{background:var(--soft);text-align:left;font:700 13px var(--fb);text-transform:uppercase;letter-spacing:.04em;color:var(--muted);padding:11px 14px}
td{padding:12px 14px;border-top:1px solid var(--line);vertical-align:top}
.dot{display:inline-block;width:14px;height:14px;border-radius:50%;margin-right:8px;vertical-align:-2px;border:1px solid rgba(0,0,0,.18)}
.dot.white{background:#fff}.dot.red{background:#e5392b}.dot.green{background:#18a558}.dot.amber{background:#f5a300}.dot.yellow{background:#f2d500}.dot.blue{background:#2f6fed}.dot.off{background:#d9dee4}
.dot.blink{animation:bl 1s infinite}.dot.slow{animation:bl 2s infinite}@keyframes bl{50%{opacity:.25}}
.sev{display:inline-block;font:700 11.5px var(--fb);border-radius:6px;padding:2px 8px;white-space:nowrap}
.sev.ok{background:#e6f6ee;color:#0a6b4c}.sev.wait{background:#fff4d6;color:#8a5a00}.sev.fix{background:#fde7e5;color:#9a1c14}
.steps{list-style:none;counter-reset:s;padding:0!important;max-width:760px}
.steps li{counter-increment:s;position:relative;padding:14px 16px 14px 62px;margin:10px 0;background:#fff;border:1px solid var(--line);border-radius:12px}
.steps li:before{content:counter(s);position:absolute;left:14px;top:12px;width:34px;height:34px;border-radius:50%;background:var(--mint);color:#fff;display:grid;place-items:center;font:800 16px var(--fd)}
.call{border-radius:14px;padding:16px 18px;margin:18px 0;max-width:760px;border:1px solid;font-size:16px}
.call b{display:block;font:700 15px var(--fd);margin-bottom:3px}
.call.tip{background:var(--mint-soft);border-color:#cfe8dd}.call.warn{background:#fff7e0;border-color:#f3dfa0}.call.stop{background:#fdeceb;border-color:#f3c3bf}
.cta{background:var(--ink);color:#fff;border-radius:18px;padding:26px;margin:38px 0;display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.cta h3{color:#fff;margin:0 0 4px;font-size:1.35rem}.cta p{margin:0;color:#c8d4de;max-width:520px}
.btn{display:inline-block;background:var(--mint);color:#fff;font:700 16px var(--fb);padding:13px 22px;border-radius:12px;text-decoration:none;border:0;cursor:pointer}
.btn:hover{background:var(--mint-d)}.btn.alt{background:#fff;color:var(--ink)}
details{border:1px solid var(--line);border-radius:12px;padding:0 16px;margin:10px 0;max-width:760px;background:#fff}
summary{cursor:pointer;font:700 17px var(--fd);padding:14px 0;list-style:none}summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--mint-d);font-size:22px;line-height:1}details[open] summary:after{content:"–"}details p{color:#2c3e50}
.pick{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0}
.pick button{font:700 16px var(--fb);background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:11px 18px;cursor:pointer;color:var(--ink)}
.pick button:hover,.pick button.on{border-color:var(--mint);background:var(--mint-soft);color:var(--mint-d)}
.note{font-size:14px;color:var(--muted);max-width:760px}
@media(max-width:640px){body{font-size:16px}.hero{padding:24px 0}.steps li{padding-left:56px}th,td{padding:10px}.cta{padding:20px}.pill{display:none}}
"""

NAV = [("/speed-test", "Speed Test"), ("/help", "Troubleshoot"), ("/moving", "Moving"), ("/compare", "Compare ISPs"), ("/providers", "Support Numbers"), ("/guides", "Guides")]

MBAR = ('<div class="mbar"><a class="mb-call" href="tel:+18884915666"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>Call YourBillCheck</a><a class="mb-zip" href="/#zipfinder">My ZIP</a></div>')
XCSS = ('.mbar{display:none}@media (max-width:760px){.mbar{display:flex;gap:10px;position:fixed;left:0;right:0;bottom:0;z-index:50;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);box-shadow:0 -6px 20px rgba(15,34,51,.08)}'
        '.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:12px;font-weight:800;text-decoration:none}'
        '.mb-call{flex:1;background:#ffd84d;color:var(--ink)}.mb-zip{padding:0 16px;border:1px solid var(--ink);color:var(--ink)}body{padding-bottom:76px}'
        '.hero .meta{display:none}.hero{padding:22px 0 18px}main table{display:block;overflow-x:auto;max-width:100%;-webkit-overflow-scrolling:touch}.byl .av{display:none}}'
        'a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid var(--mint);outline-offset:2px}'
        '.call.tip{background:var(--mint-soft);border-radius:16px}.hl{background:linear-gradient(transparent 55%,#ffd84d 55%)}'
        '.crumbs a{display:inline-block;padding:6px 0}')

def shell(path, title, desc, h1, lead, body, faq=None, crumbs=None, chips=None, jsonld_extra=None, date="2026-11-22", script="", checked="November 22, 2026", author=None):
    url = SITE + path
    crumbs = crumbs or [("Home", SITE + "/"), (h1, url)]
    ld = [{"@type": "Article", "headline": h1, "description": desc, "mainEntityOfPage": url, "dateModified": date, "datePublished": "2026-11-22",
           "author": author or {"@type": "Organization", "name": "YourBillCheck"}, "publisher": {"@type": "Organization", "name": "YourBillCheck", "url": SITE}},
          {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    if jsonld_extra: ld += jsonld_extra
    fq = ""
    if faq:
        ld.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faq]})
        fq = "<h2>Frequently asked questions</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faq)
    ldj = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False).replace("</", "<\\/")
    bar = "".join(f'<a href="{u}"{" class=on" if path==u or path.startswith(u+"/") else ""}>{t}</a>' for u, t in NAV)
    cr = " › ".join(f'<a href="{esc(u)}">{esc(n)}</a>' for n, u in crumbs[:-1])
    chip_html = "".join(f'<span class="chip">{esc(c)}</span>' for c in (chips or []))
    return ("<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>{esc(title)}</title><meta name=\"description\" content=\"{esc(desc)}\"><link rel=\"canonical\" href=\"{url}\"><link rel=\"icon\" type=\"image/png\" sizes=\"48x48\" href=\"/favicon-48.png\"><link rel=\"apple-touch-icon\" href=\"/apple-touch-icon.png\"><meta name=\"robots\" content=\"index,follow,max-image-preview:large,max-snippet:-1\">"
            f"<meta property=\"og:title\" content=\"{esc(title)}\"><meta property=\"og:description\" content=\"{esc(desc)}\"><meta property=\"og:type\" content=\"article\"><meta property=\"og:url\" content=\"{url}\"><meta name=\"theme-color\" content=\"#0a8f6a\">"
            f"{FONTS}<style>{CSS}{chrome.CSS}{XCSS}</style><script type=\"application/ld+json\">{ldj}</script></head><body>"
            + chrome.header() +
            f"<section class=\"hero\"><div class=\"wrap\"><p class=\"crumbs\">{cr}</p><h1>{esc(h1)}</h1><p class=\"lead\">{lead}</p><div class=\"meta\">{chip_html}<span class=\"chip\">Checked {checked}</span></div></div></section>"
            f"<main><div class=\"wrap\">{body}{fq}"
            "<p class=\"note\"><em>YourBillCheck is independent and not affiliated with any provider named here. Provider names identify their services. "
            f"Facts last checked {checked}. Equipment, prices and phone numbers vary by region and change, so confirm with your provider. Commissions do not affect the order of results.</em></p>"
            "<div class=\"cta\"><div><h3>Not sure which provider serves your address?</h3><p>Enter your ZIP code to see who reports service nearby, with speeds and starting prices.</p></div><a class=\"btn alt\" href=\"/\">Check my ZIP code</a></div>"
            "</div></main>"
            + chrome.footer() +
            MBAR + f"{script}{chrome.JS}</body></html>")

def dot(color, mode=""):
    return f'<span class="dot {color} {mode}"></span>'
