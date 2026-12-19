#!/usr/bin/env python3
"""Builds the PARACENT website into site/.

Usage:  python3 build.py

- Contact details live in src/site.json (edit there, then rebuild).
- Page bodies live in src/pages/*.html. Each starts with a META comment and can use
  tokens such as {{BOOK}}, {{SOL_CARDS:paragrow,paraadmit}}, {{GROUPS}}, {{FAQ}} …
- Solutions, FAQ, steps and models are defined once below and reused on every page.
The output in site/ is plain static HTML: Netlify serves it as is (no build step there).
"""
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "site"
C = json.loads((SRC / "site.json").read_text())
URL = C["url"].rstrip("/")
e = html.escape

# ---------------------------------------------------------------- icons
ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.2-.4.7-1.3a.5.5 0 000-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.7 11.9 11.9 0 004.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 001.8-1.3 2.2 2.2 0 00.2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.1-7-11a7 7 0 0114 0c0 4.9-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "blocks": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="13" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/><rect x="8" y="3" width="8" height="8" rx="1"/></svg>',
    "school": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21h18M5 21V10l7-5 7 5v11M10 21v-5h4v5"/><path d="M12 5V2h3"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5M9 8h6M9 11h4"/></svg>',
    "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
}

LOGO = ('<svg viewBox="0 0 56 36" aria-hidden="true">'
        '<path d="M1 6.5H55M1 29.5H55" stroke="{line}" stroke-width="3.6" stroke-linecap="round"/>'
        '<path d="M11 35L19 1" stroke="#c9992f" stroke-width="4.6" stroke-linecap="round"/>'
        '<ellipse cx="29" cy="18" rx="4.2" ry="6.2" fill="none" stroke="#c9992f" stroke-width="3"/>'
        '<ellipse cx="41" cy="18" rx="4.2" ry="6.2" fill="none" stroke="#c9992f" stroke-width="3"/></svg>')

BOARDS = ["SSC", "CBSE", "ICSE", "IGCSE", "IB", "Cambridge"]

# ---------------------------------------------------------------- solutions
# id, name, group, area title, outcome promise, short description, included items, best for
SOL = [
    ("paragrow", "ParaGrow", "Growth", "New revenue from idle space",
     "Empty classrooms earning a second income after school hours.",
     "Your building sits empty for half the day. We help you use it for programmes parents already want, and help you launch them.",
     ["Evening coaching, Grades 1–10", "Day care and extended hours", "Activity classes and camps", "Launch campaign to parents"],
     ["Preschools", "Schools"], True),
    ("paraadmit", "ParaAdmit", "Growth", "Admissions & marketing",
     "A clear plan to turn enquiries into admissions.",
     "A season-by-season admissions plan, local campaigns and a follow-up routine, so fewer enquiries go cold.",
     ["Admission-season plan", "Social media and local campaigns", "Open houses and demo days", "Enquiry follow-up scripts"],
     ["Preschools", "Schools", "Coaching classes"], True),
    ("paraops", "ParaOps", "Operations", "Daily operations",
     "Every day runs the same smooth way, even when you're away.",
     "Written routines your team can follow, so quality doesn't depend on one person being on campus.",
     ["SOPs and checklists", "Parent communication templates", "Payment collection and receipts", "Safety and compliance checks"],
     ["Preschools", "Schools", "Coaching classes"], False),
    ("parapeople", "ParaPeople", "Operations", "Hiring & HR",
     "Hire the right teachers and give them reasons to stay.",
     "From finding candidates to a clear handbook and fair appraisals, so good staff know what's expected and how they grow.",
     ["Hiring teachers and staff", "Induction and onboarding", "Staff handbook and roles", "Appraisal formats"],
     ["Preschools", "Schools", "Coaching classes"], False),
    ("paratrain", "ParaTrain", "Academics", "Teacher training",
     "Teachers confident with this year's syllabus, whatever your board.",
     "Practical, classroom-ready training built around your board's syllabus and approach, with follow-up after the session.",
     ["Syllabus training for SSC, CBSE, ICSE, IGCSE, IB and Cambridge", "Pre-vocational training, SSC board", "Vocational trainer programme", "NEP classroom practice", "Early-years and leadership training"],
     ["Preschools", "Schools", "Coaching classes"], False),
    ("paraskills", "ParaSkills", "Academics", "Vocational programmes",
     "Practical life skills for children, and a new programme to offer.",
     "A ready-to-run skills programme for children, with kits, session guides and exhibitions parents can attend.",
     ["Saturday skills programme, age 9+", "Household repair and life skills", "Project kits and session guides", "Parent exhibitions"],
     ["Schools"], False),
    ("paraassess", "ParaAssess", "Academics", "Assessments & resources",
     "Board-pattern papers with answer keys, ready when you need them.",
     "Question papers, tests and progress cards for Grades 1–10, made to your board's pattern and carrying your institution's name.",
     ["Question papers with answer keys, Grades 1–10", "Patterns for SSC, CBSE, ICSE, IGCSE, IB and Cambridge", "Paper checking", "Progress cards", "Checklists and chapter tests"],
     ["Schools", "Coaching classes"], False),
    ("paraquality", "ParaQuality", "Academics", "Academic quality",
     "See clearly where teaching is strong and where it needs support.",
     "Planning, classroom observation and regular reviews, each ending in a clear action plan for your team.",
     ["Academic year planning", "Classroom observation", "Department-wise check-ins", "Action plan after each review"],
     ["Schools"], False),
    ("paraevents", "ParaEvents", "Events", "Events & celebrations",
     "Memorable annual days and celebrations, without the last-minute stress.",
     "We plan and run your big days with your team, so they show your institution at its best to current and future parents.",
     ["Annual day and sports day", "Graduation and prize day", "Festivals and parent workshops", "Exhibitions"],
     ["Preschools", "Schools"], False),
]
S = {s[0]: s for s in SOL}
GROUPS = [
    ("Fill seats and earn more", ["paraadmit", "paragrow", "paraevents"]),
    ("Run smoothly every day", ["paraops", "parapeople"]),
    ("Teach better", ["paratrain", "paraquality", "paraassess", "paraskills"]),
]


def need_label(sid):
    s = S[sid]
    return f"{s[1]} · {s[3]}"


NEED_OPTIONS = ["Not sure yet — suggest for me"] + [need_label(s[0]) for s in SOL] + ["Something else"]

# ---------------------------------------------------------------- FAQ
FAQ = [
    ("Is the first visit really free?",
     "Yes. We walk through your campus and talk with you and your team, on the spot, about where admissions, revenue or teaching could improve. It is free and there is no obligation to go further."),
    ("What investment is involved?",
     "It depends on how we work together. In a <b>Growth partnership</b> there is no upfront investment: we earn only a share of the extra revenue we help create, and the starting point and our share are agreed with you before any work starts. An <b>Annual partnership</b> is one investment for the solutions you choose for the year, with one coordinator. A <b>One-time project</b> is one clear investment for a single training day, event or hiring drive."),
    ("Do you work with our board?",
     "Yes. We work with institutions on every board: SSC (Maharashtra State Board), CBSE, ICSE, IGCSE, IB and Cambridge. Training, papers and plans are built around your board's syllabus and pattern."),
    ("Will you take over our school or replace our staff?",
     "No. We are not a franchise. We work alongside your team, your decisions stay yours and your brand stays on everything. That is what our name means: two parallel lines, your team and ours."),
    ("Can we start with just one thing?",
     "Yes. Many institutions begin with a single project, such as a teacher training day, an annual day or a hiring drive, and add more later if it helps."),
    ("How will we know it's working?",
     "In the Plan stage we agree solutions, owners, dates and targets with you. Then we review progress together every month until those targets are met."),
    ("Which areas do you cover?",
     "Navi Mumbai, Panvel and Thane. Our office is in CBD Belapur, and we come to your campus."),
    ("We're a small preschool or coaching class. Is this for us?",
     "Yes. Preschools, day cares and coaching classes are core to what we do. For coaching classes we support Grades 1–10."),
]

STEPS = [
    ("Visit", "A free campus walk-through and an honest conversation with your team.", True),
    ("Diagnose", "Where revenue, admissions or quality is slipping.", False),
    ("Plan", "Solutions, owners, dates and targets, agreed together.", False),
    ("Run together", "We set up and work alongside your team.", False),
    ("Review", "Monthly reviews until the targets are met.", False),
]

# ---------------------------------------------------------------- partials
def wa_url(text="Hello PARACENT, I would like to book a free campus visit."):
    return f"https://wa.me/{C['whatsapp_digits']}?text={quote(text)}"


def chips(label=True):
    lab = '<p class="chips-label">Every board</p>' if label else ""
    return lab + '<ul class="chips" aria-label="Boards we work with">' + "".join(f"<li>{b}</li>" for b in BOARDS) + "</ul>"


def sol_card(sid, highlight=False):
    s = S[sid]
    items = "".join(f"<li>{e(i)}</li>" for i in s[6])
    return (f'<article class="card{" hl" if highlight else ""}"><p class="tag">{s[1]} · {e(s[2])}</p>'
            f"<h3>{e(s[4])}</h3><p>{e(s[5])}</p>"
            f'<p class="inc">What\'s included</p><ul>{items}</ul>'
            f'<div class="acts"><a class="tl" href="#book" data-need="{e(need_label(sid))}">Ask about {s[1]} <span class="arr" aria-hidden="true">→</span></a>'
            f'<a class="tl" href="/solutions/#{sid}">Full details</a></div></article>')


def sol_cards(ids):
    ids = [i.strip() for i in ids.split(",")]
    return '<div class="sol">' + "".join(sol_card(i) for i in ids) + "</div>"


def groups():
    out = []
    for title, ids in GROUPS:
        lis = "".join(f'<li><a href="/solutions/#{i}"><b>{S[i][1]}</b><span>{e(S[i][4])}</span></a></li>' for i in ids)
        out.append(f'<div class="grp"><h3><i></i>{e(title)}</h3><ul>{lis}</ul></div>')
    return '<div class="groups">' + "".join(out) + "</div>"


def sol_full():
    jump = '<ul class="jump">' + "".join(f'<li><a href="#{s[0]}">{s[1]}</a></li>' for s in SOL) + "</ul>"
    items = []
    for s in SOL:
        sid, name, grp, area, outcome, desc, inc, best, growth = s
        lis = "".join(f"<li>{e(i)}</li>" for i in inc)
        extra = ""
        if sid == "paratrain":
            extra = '<p><a class="tl" href="/teacher-training/">See all training tracks <span class="arr" aria-hidden="true">→</span></a></p>'
        badge = '<span class="badge">Available as a Growth partnership: no upfront investment</span>' if growth else ""
        items.append(
            f'<section class="sitem" id="{sid}" aria-labelledby="{sid}-h"><div>'
            f'<p class="tag">{name} · {e(grp)}</p><h2 id="{sid}-h">{e(area)}</h2>'
            f'<p class="lead">{e(outcome)}</p><p>{e(desc)}</p>'
            f'<p class="for"><b>Best for:</b> {e(", ".join(best))}</p>{badge}</div>'
            f'<div><h3>What\'s included</h3><ul>{lis}</ul>{extra}'
            f'<a class="btn g sm" href="#book" data-need="{e(need_label(sid))}">Ask about {name} <span class="arr" aria-hidden="true">→</span></a></div></section>')
    return jump + '<div class="sfull">' + "".join(items) + "</div>"


def steps():
    lis = "".join(
        f'<li{" class=free" if free else ""}><b>{e(t)}{"<em>Free</em>" if free else ""}</b><span>{e(d)}</span></li>'
        for t, d, free in STEPS)
    return f'<ol class="steps">{lis}</ol>'


def models():
    return '''<div class="models">
  <article class="model star"><span class="flag">No upfront investment</span>
    <h3>Growth partnership</h3>
    <p class="big">We earn only from the extra revenue we help create.</p>
    <dl>
      <div><dt>Best for</dt><dd>New income and admissions: ParaGrow and ParaAdmit.</dd></div>
      <div><dt>How you invest</dt><dd>Nothing upfront. We take an agreed share of the extra revenue, measured from a starting point we agree with you before work begins.</dd></div>
      <div><dt>Commitment</dt><dd>Targets, our share and the duration are agreed with you before we start.</dd></div>
    </dl>
    <a class="tl" href="#book" data-need="ParaGrow · New revenue from idle space">Talk about a growth partnership <span class="arr" aria-hidden="true">→</span></a>
  </article>
  <article class="model">
    <h3>Annual partnership</h3>
    <p class="big">Your chosen solutions for the year, with one coordinator.</p>
    <dl>
      <div><dt>Best for</dt><dd>Institutions that want steady support across operations, training and quality.</dd></div>
      <div><dt>How you invest</dt><dd>One annual investment for the solutions you choose.</dd></div>
      <div><dt>Commitment</dt><dd>One academic year, with monthly reviews.</dd></div>
    </dl>
    <a class="tl" href="#book">Plan an annual partnership <span class="arr" aria-hidden="true">→</span></a>
  </article>
  <article class="model">
    <h3>One-time project</h3>
    <p class="big">A single training day, event or hiring drive.</p>
    <dl>
      <div><dt>Best for</dt><dd>Trying us out, or a specific need right now.</dd></div>
      <div><dt>How you invest</dt><dd>One clear investment for one project.</dd></div>
      <div><dt>Commitment</dt><dd>Just that project.</dd></div>
    </dl>
    <a class="tl" href="#book">Start with one project <span class="arr" aria-hidden="true">→</span></a>
  </article>
</div>'''


def promises():
    return '''<div class="prom">
  <div class="yes"><h3>We will</h3><ul>
    <li>Work on your campus, alongside your own team.</li>
    <li>Agree targets with you before we start.</li>
    <li>Review progress with you every month until the targets are met.</li>
    <li>Keep your institution's name and brand on everything we make.</li>
  </ul></div>
  <div class="no"><h3>We won't</h3><ul>
    <li>Promise admission numbers before we have seen your campus.</li>
    <li>Put our brand above yours.</li>
    <li>Ask for any upfront investment in a Growth partnership.</li>
    <li>Use one template for every board and every institution.</li>
  </ul></div>
</div>'''


def not_franchise():
    return '''<div class="nf">
  <div>
    <p class="eb">Not a franchise</p>
    <h2>A second team <em>inside your institution.</em></h2>
    <p class="lead">Franchises take over your name. Consultants visit once and leave a report. We do neither. We work on your campus, next to your staff, until the targets we agree are met.</p>
  </div>
  <ul class="ticks">
    <li><div><b>Your name stays on everything</b><span>Question papers, parent material and campaigns carry your institution's brand, not ours.</span></div></li>
    <li><div><b>Your team, with extra hands</b><span>We set things up and work alongside your staff, so the improvements stay after we step back.</span></div></li>
    <li><div><b>Your decisions</b><span>We recommend and plan together. You decide.</span></div></li>
    <li><div><b>Built around your board</b><span>SSC, CBSE, ICSE, IGCSE, IB or Cambridge: no one-size-fits-all templates.</span></div></li>
  </ul>
</div>'''


def faq_html(items=None):
    items = items or FAQ
    out = "".join(f"<details><summary>{e(q)}</summary><div><p>{a}</p></div></details>" for q, a in items)
    return f'<div class="faq">{out}</div>'


TYPES = ["Preschool / day care", "School (SSC)", "School (CBSE / ICSE)", "School (IGCSE / IB / Cambridge)", "Coaching class", "Other"]


def book(preset=""):
    pills = "".join(
        f'<label><input type="radio" name="type" value="{e(t)}"{" checked" if t == preset else ""}><span>{e(t)}</span></label>'
        for t in TYPES)
    opts = "".join(f"<option>{e(o)}</option>" for o in NEED_OPTIONS)
    return f'''<section class="band book alt" id="book" aria-labelledby="book-h">
  <div class="wrap">
    <div>
      <p class="eb">Free campus visit</p>
      <h2 id="book-h">Book your free campus visit.</h2>
      <p class="lead">Takes under a minute. Only your name and number are needed.</p>
      <ol class="next">
        <li><div><b>We call you</b><span>Within one working day, to fix a time that suits you.</span></div></li>
        <li><div><b>We visit your campus, free</b><span>A walk-through and an honest conversation with you and your team.</span></div></li>
        <li><div><b>You decide</b><span>If it makes sense, we plan the next step together. No obligation.</span></div></li>
      </ol>
      <ul class="direct">
        <li><a href="tel:+{C["phone_digits"]}">{ICON["phone"]}<span><small>Call us</small>{e(C["phone_show"])}</span></a></li>
        <li><a href="{e(wa_url())}" target="_blank" rel="noopener">{ICON["wa"]}<span><small>WhatsApp</small>Message us on WhatsApp</span></a></li>
        <li><a href="mailto:{e(C["email"])}">{ICON["mail"]}<span><small>Email</small>{e(C["email"])}</span></a></li>
      </ul>
    </div>
    <form class="bf" id="bf" name="callback" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="bot-field" novalidate>
      <input type="hidden" name="form-name" value="callback">
      <p class="hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
      <h3>Your details</h3>
      <div class="row">
        <div><label for="nm">Your name <span class="req">(required)</span></label><input type="text" id="nm" name="name" autocomplete="name" required aria-describedby="nm-err"><p class="ferr" id="nm-err"></p></div>
        <div><label for="ph">Phone or WhatsApp <span class="req">(required)</span></label><input type="tel" id="ph" name="phone" inputmode="tel" autocomplete="tel" placeholder="10-digit mobile number" required aria-describedby="ph-err"><p class="ferr" id="ph-err"></p></div>
      </div>
      <fieldset><legend>Your institution</legend><div class="pills">{pills}</div></fieldset>
      <details><summary>Add more details (optional)</summary>
        <div><label for="inst">Institution name</label><input type="text" id="inst" name="institution" autocomplete="organization"></div>
        <div><label for="need">What would you like help with?</label><select id="need" name="need">{opts}</select></div>
        <div><label for="msg">Anything else we should know?</label><textarea id="msg" name="message" rows="3"></textarea></div>
      </details>
      <div class="go">
        <button class="btn g" id="sb" type="submit">Book my free visit <span class="arr" aria-hidden="true">→</span></button>
        <p class="fine">Free, with no obligation. We'll only use your number to contact you about your visit.</p>
        <p id="ok" role="status" aria-live="polite"></p>
      </div>
    </form>
  </div>
</section>'''


TOKENS = {
    "GROUPS": lambda a: groups(),
    "SOL_FULL": lambda a: sol_full(),
    "SOL_CARDS": lambda a: sol_cards(a),
    "STEPS": lambda a: steps(),
    "MODELS": lambda a: models(),
    "PROMISES": lambda a: promises(),
    "NOT_FRANCHISE": lambda a: not_franchise(),
    "FAQ": lambda a: faq_html([FAQ[int(i)] for i in a.split(",")] if a else None),
    "CHIPS": lambda a: chips(a != "nolabel"),
    "BOOK": lambda a: book(a),
    "WA_URL": lambda a: e(wa_url(a) if a else wa_url()),
    "PHONE": lambda a: C["phone_digits"],
    "PHONE_SHOW": lambda a: e(C["phone_show"]),
    "EMAIL": lambda a: e(C["email"]),
    "ICON": lambda a: ICON[a],
    "LOGO_DARK": lambda a: LOGO.format(line="#eef0ea"),
}


def expand(text):
    return re.sub(r"\{\{([A-Z_]+)(?::([^}]*))?\}\}", lambda m: TOKENS[m.group(1)](m.group(2) or ""), text)


# ---------------------------------------------------------------- layout
NAV = [("/preschools/", "Preschools"), ("/schools/", "Schools"), ("/coaching-classes/", "Coaching classes"),
       ("/solutions/", "Solutions"), ("/teacher-training/", "Teacher training"), ("/#how", "How we work")]


def nav_html(path, cls):
    lis = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == path else ""
        lis.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return lis


def jsonld_org():
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": URL + "/#org",
        "name": "PARACENT Education",
        "alternateName": "PARACENT",
        "description": "Education services partner for preschools, schools and coaching classes on every board: admissions, new revenue, operations, hiring, teacher training, assessments, academic quality and events.",
        "url": URL + "/",
        "logo": URL + "/assets/logo.svg",
        "image": URL + "/assets/og.png",
        "telephone": "+" + C["phone_digits"],
        "email": C["email"],
        "address": {"@type": "PostalAddress", "streetAddress": C["street"], "addressLocality": C["locality"],
                    "addressRegion": C["region"], "postalCode": C["postcode"], "addressCountry": "IN"},
        "areaServed": [{"@type": "City", "name": n} for n in ("Navi Mumbai", "Panvel", "Thane")],
        "knowsAbout": [f"{b} board" for b in BOARDS] + ["Teacher training", "School admissions", "School operations"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "PARACENT solutions", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": f"{s[1]}: {s[3]}", "description": s[4],
                                               "url": f"{URL}/solutions/#{s[0]}"}} for s in SOL]},
    }


def jsonld_faq():
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
        for q, a in FAQ]}


def jsonld_crumbs(path, crumb):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": URL + "/"},
        {"@type": "ListItem", "position": 2, "name": crumb, "item": URL + path}]}


LAYOUT = (SRC / "layout.html").read_text()


def render(meta, body):
    path = meta["path"]
    ld = []
    if meta.get("org"):
        ld += [jsonld_org(), jsonld_faq()]
    if meta.get("crumb"):
        ld.append(jsonld_crumbs(path, meta["crumb"]))
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    robots = '<meta name="robots" content="noindex">' if meta.get("noindex") else ""
    canon = "" if meta.get("noindex") else f'<link rel="canonical" href="{URL}{path}">'
    book_href = "#book" if "{{BOOK" in body else "/#book"
    page = LAYOUT
    rep = {
        "%TITLE%": e(meta["title"]), "%DESC%": e(meta["desc"]), "%URL%": URL + path, "%CANON%": canon,
        "%ROBOTS%": robots, "%JSONLD%": ld_html, "%BODY%": expand(body),
        "%NAV%": "".join(nav_html(path, "nav")), "%MNAV%": "".join(nav_html(path, "mm")),
        "%BOOK%": book_href, "%LOGO%": LOGO.format(line="#1f5a3a"), "%LOGO_DARK%": LOGO.format(line="#eef0ea"),
        "%PHONE%": C["phone_digits"], "%PHONE_SHOW%": e(C["phone_show"]), "%WA%": e(wa_url()),
        "%EMAIL%": e(C["email"]), "%STREET%": e(C["street"]), "%LOCALITY%": e(C["locality"]),
        "%POSTCODE%": e(C["postcode"]), "%SITE%": URL, "%WA_DIGITS%": C["whatsapp_digits"],
        "%I_PHONE%": ICON["phone"], "%I_WA%": ICON["wa"], "%I_CAL%": ICON["cal"],
        "%FSOL%": "".join(f'<li><a href="/solutions/#{s[0]}">{s[1]}</a></li>' for s in SOL),
    }
    for k, v in rep.items():
        page = page.replace(k, v)
    leftover = re.findall(r"%[A-Z_]+%|\{\{[A-Z_]+", page)
    assert not leftover, f"unreplaced tokens in {path}: {leftover}"
    return page


def main():
    sitemap = []
    for f in sorted((SRC / "pages").glob("*.html")):
        raw = f.read_text()
        m = re.match(r"<!--META\s*(\{.*?\})\s*-->\n", raw, re.S)
        assert m, f"{f.name}: missing META"
        meta = json.loads(m.group(1))
        out = OUT / meta["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(meta, raw[m.end():]))
        if not meta.get("noindex"):
            sitemap.append(URL + meta["path"])
        print("built", out.relative_to(ROOT))
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in sitemap) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
    (OUT / "assets" / "logo.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 36">'
        + LOGO.format(line="#1f5a3a").split(">", 1)[1])
    print("built site/sitemap.xml, site/robots.txt, site/assets/logo.svg")


if __name__ == "__main__":
    main()
