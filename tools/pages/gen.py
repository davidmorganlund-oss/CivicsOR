"""Generator for CivicsOR's static pages (guides, Engage, reps, calendar shell).
Run: python3 tools/pages/gen.py  -- writes plain HTML into site/.
Spanish pages (site/es/) come from the same file: the calendar, the address
lookup, About, Privacy, a short Spanish Engage page, and the guides in
tools/pages/guides_or_es.py. A guide with a Spanish twin gets an Español link
and hreflang tags automatically."""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import guides_or
import guides_or2  # noqa: E402
import guides_or_es  # noqa: E402

SITE = Path(__file__).resolve().parents[2] / "site"
# The shared page builder (head, banner, footer, guide and Engage templates,
# search tags) lives in the Civics engine, checked out into engine/.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "engine" / "pages"))
from framework import Site, REPORT  # noqa: E402

site = Site()
# The reps page also loads three state district maps and, for Portland and
# Multnomah County addresses, the City's and County's district maps (JSONP).
REPS_SCRIPTS = " https://services.arcgis.com https://maps.oda.oregon.gov https://www.portlandmaps.com https://www3.multco.us"


# ---------- guides ----------
ALL = {**guides_or.G, **guides_or2.G}
# Browser-tab (search result) titles for English guides, worded the way people
# search, usually with "Oregon" in them. The page heading keeps the full title.
TITLE_SEO = {
    "courts": "Oregon court system: how the courts work",
    "public-records-requests": "Oregon public records: how to request them",
    "public-meetings-law": "Oregon Public Meetings Law: what it requires",
    "speak-at-a-public-meeting": "Public comment: how to speak at an Oregon meeting",
    "boards-and-commissions": "Oregon boards and commissions: how to serve",
    "campaign-finance": "Oregon campaign finance and ORESTAR reports",
    "state-budgets": "Oregon state budget process and how to weigh in",
    "federal-budget": "The federal budget process and where you weigh in",
    "local-government": "How Oregon local government works",
    "constitution": "The U.S. and Oregon constitutions explained",
    "state-agencies": "Oregon state agencies: which one does what",
    "federal-agencies": "Working with federal agencies from Oregon",
    "running-for-office": "Running for office in Oregon",
    "state-initiatives": "Oregon initiatives and referendums",
    "local-ballot-measures": "Oregon local ballot measures: bonds and levies",
    "volunteer-and-public-service": "Volunteering and public service jobs in Oregon",
    "contact-your-representatives": "How to contact your Oregon representatives",
    "weigh-in-on-a-state-bill": "How to testify or weigh in on an Oregon bill",
}
for _k, _v in TITLE_SEO.items():
    assert len(_v + " | CivicsOR") <= 60, (_k, len(_v))


for slug, g in ALL.items():
    site.guide(slug, g, title=TITLE_SEO.get(slug), alt=("../es/guides/" + slug + ".html") if slug in guides_or_es.G else None)

# ---------- engage ----------
SECTIONS = [
    ("Start here", [
        ("reps.html", "Who represents you", "Enter your address to see your state legislators, members of Congress, and your city and county."),
        ("guides/contact-your-representatives.html", None, "Picking the right office and writing a message that gets read."),
        ("guides/voting-in-oregon.html", None, "Registering, returning your ballot on time, and voting after a conviction."),
    ]),
    ("Your city and county", [
        ("guides/local-government.html", None, "Counties, cities, Metro, special districts, and Oregon's land use system."),
        ("guides/speak-at-a-public-meeting.html", None, "What Oregon's Public Meetings Law gives you, what it doesn't, and how to use two minutes well."),
        ("guides/public-meetings-law.html", None, "Notice, executive sessions, minutes, and what to do when a board breaks the rules."),
        ("guides/public-records-requests.html", None, "How to ask for emails, contracts and reports, what it costs, the deadlines, and what to do if they say no."),
        ("guides/your-neighborhood.html", None, "Neighborhood associations, county engagement programs, and getting notice of land use decisions near you."),
        ("guides/your-school-board.html", None, "What school boards decide, May elections, and how to speak up or run."),
        ("guides/local-ballot-measures.html", None, "Bonds, levies, the double majority, and reading your voters' pamphlet."),
    ]),
    ("The State of Oregon", [
        ("guides/legislature.html", None, "Who's in it, long and short sessions, how a bill moves, and where your voice counts."),
        ("guides/weigh-in-on-a-state-bill.html", None, "Testifying in person or remotely, written testimony, and the timing that catches people."),
        ("guides/state-budgets.html", None, "The two-year state budget, the kicker, and the local budget committees residents sit on."),
        ("guides/state-agencies.html", None, "The Oregon Bulletin, commenting on proposed rules, and getting help with an agency."),
        ("guides/state-initiatives.html", None, "Initiatives, referendums and referrals, the signature rules, and the Citizens' Initiative Review."),
        ("guides/constitution.html", None, "What Oregon's constitution does and how voters change it."),
        ("guides/courts.html", None, "How the courts fit together, elected judges, jury service and watching a case."),
        ("guides/boards-and-commissions.html", None, "Applying to state and local boards, and what serving involves."),
    ]),
    ("Elections and campaigns", [
        ("guides/running-for-office.html", None, "Which offices are up when, how to file, and the deadlines."),
        ("guides/campaign-finance.html", None, "Looking up campaign money in ORESTAR, and Oregon's new contribution limits."),
        ("guides/federal-offices.html", None, "Congress and the President: who can run and how Oregon runs those elections."),
    ]),
    ("Federal", [
        ("guides/federal-agencies.html", None, "Casework help, public lands decisions, commenting on rules and FOIA requests."),
        ("guides/federal-budget.html", None, "How Congress writes the budget and where you can weigh in."),
    ]),
    ("Skills", [
        ("guides/two-minute-pitch.html", None, "A simple shape for making your case in the time you get."),
        ("guides/read-a-bill-or-agenda.html", None, "Bill numbers, bold type and brackets, consent agendas and packets."),
        ("guides/problem-to-policy.html", None, "Finding the right level of government and shaping a specific ask."),
        ("guides/media-literacy.html", "Media literacy", "Quick habits for sorting good information from bad."),
        ("guides/volunteer-and-public-service.html", None, "Volunteering, giving wisely, and public service jobs."),
    ]),
]
blocks, listed = [], set()
for i, (heading, items) in enumerate(SECTIONS):
    style = ' style="margin-top: 20px"' if i else ""
    rows = []
    for href, label, blurb in items:
        if href.startswith("guides/"):
            slug = href[7:-5]
            listed.add(slug)
            label = label or ALL[slug]["title"]
        rows.append(f'    <li><a href="{href}">{html.escape(label)}<span>{html.escape(blurb)}</span></a></li>')
    blocks.append(f'  <h2{style}>{heading}</h2>\n  <ul class="guide-links">\n' + "\n".join(rows) + "\n  </ul>")
assert listed == set(ALL), (listed ^ set(ALL))
site.page("engage.html", body=f'''

<section class="hero plain"><div class="wrap">
  <h1>Engage: how to take part, from your block to Congress.</h1>
  <p class="lede">Plain-language guides to how government works in Oregon and where you can step in. Every guide lists its sources so you can check them yourself. More guides are on the way.</p>
</div></section>

<main class="wrap" id="guides" style="padding-block: 32px 64px; display: flex; flex-direction: column; gap: 20px">
{chr(10).join(chr(10) + b if i else b for i, b in enumerate(blocks))}
</main>

''',
          title="Oregon civics guides: how to take part | CivicsOR",
          desc="Plain-language guides to how government works in Oregon and where you can step in.",
          current="engage",
          alt="es/engage.html",
          skip=("#guides", "Skip to guides"),
          foot="Guides are written in plain language, list their sources, and are built to work with screen readers.")

# ---------- calendar ----------
site.page("index.html", body=f'''

<section class="hero"><div class="wrap">
  <p class="eyebrow light">Community Calendar</p>
  <h1>Find out what your community is deciding this week.</h1>
  <p class="lede">City councils, county commissioners, public hearings and the Legislature, from across Oregon, in one calendar. Pick where you live and we'll show you what's near you.</p>
  <form class="search" id="search">
    <div class="field">
      <label for="county">County</label>
      <select id="county"><option value="">Pick your county</option></select>
    </div>
    <div class="field">
      <label for="city">City</label>
      <select id="city" disabled><option value="">Pick a county</option></select>
    </div>
  </form>
  <p class="small"><span id="coverage">Meetings from across Oregon, with links to each county's own page where we can't read its calendar yet.</span> No account needed, and your choice stays in your browser.</p>
</div></section>

<div class="wrap layout">
  <main class="main" id="events">
    <div class="heading">
      <h2 id="heading">Coming up across Oregon</h2>
      <span id="range"></span>
    </div>
    <p class="muted" id="place-msg" role="status" hidden></p>
    <div class="find">
      <label for="q">Search meetings and agendas</label>
      <input id="q" type="search" placeholder="Try zoning, library, budget, schools" autocomplete="off">
    </div>
    <div class="chips" role="group" aria-label="Filter by type" id="chips"></div>
    <div class="list" id="list" aria-live="polite"><p class="empty">Loading events…</p></div>
    <button class="more" id="more" type="button" hidden>Show two more weeks</button>
  </main>

  <aside class="side">
    <div class="card">
      <h2>Get it on your phone</h2>
      <p id="subscribe-text">Subscribe once and these meetings show up in the calendar app you already use.</p>
      <a class="link" id="subscribe" href="data/ics/statewide.ics">Subscribe to Oregon Legislature committee meetings</a>
      <p style="margin-top: 14px">Want to hear when something changes? The <a id="feed" href="data/feeds/statewide.xml">what's-new feed</a> lists new meetings, newly posted agendas and cancellations. Add it to a feed reader, or to a free feed-to-email service to get it by email.</p>
    </div>
    <div class="card" id="app-tip">
      <h2>Use it like an app</h2>
      <p>Add CivicsOR to your home screen and it opens like an app, even without a signal. On iPhone, tap Share, then <strong>Add to Home Screen</strong>. On Android, tap the menu, then <strong>Install app</strong> or <strong>Add to Home screen</strong>.</p>
    </div>
    <div class="card">
      <h2>Two time zones</h2>
      <p>Each meeting is listed in its own local time: Pacific for nearly all of Oregon, Mountain for most of Malheur County.</p>
    </div>
    <div class="card">
      <h2>The Legislature, day by day</h2>
      <p>Committee hearings with their agendas, and how to sign up to testify in person or remotely. The 2027 long session starts in January.</p>
      <a class="link" href="legislature.html">See what's coming up at the Capitol</a>
    </div>
    <div class="card warm">
      <span class="eyebrow">Engage</span>
      <h2>First time at a public meeting?</h2>
      <p>What Oregon law lets you do, what to say in two minutes, and what happens after you speak.</p>
      <a class="link" href="guides/speak-at-a-public-meeting.html">Read the guide</a>
    </div>
  </aside>
</div>

''',
          title="CivicsOR: Oregon public meetings calendar and guides",
          desc="See what your city council, county commissioners, Metro and the Oregon Legislature are deciding this week, and how to make your voice heard.",
          share="Get Engaged, Oregon: what your community is deciding this week",
          current="calendar",
          alt="es/",
          skip=("#events", "Skip to events"),
          foot='Listings come straight from public agency calendars and are refreshed every night. <span id="updated"></span> Schedules change, so confirm with the host before you go.',
          tail=f'''

<script src="app.js"></script>''')

# ---------- representatives ----------
site.page("reps.html", body=f'''

<section class="hero"><div class="wrap">
  <h1>Find who represents you.</h1>
  <p class="lede">Enter an Oregon street address to see every district you live in, from Congress down to your fire district, plus your state senator, state representative and members of Congress and how to reach them.</p>
  <form class="search" id="lookup">
    <div class="field wide">
      <label for="address">Street address</label>
      <input id="address" name="address" type="text" autocomplete="street-address" placeholder="900 Court St NE, Salem">
    </div>
    <button class="btn" type="submit">Look up</button>
  </form>
  <p class="small">Your address is sent from your browser to the U.S. Census Bureau's address lookup to find your districts. Only the map point it returns, not your address, goes to public state maps to find your fire, education and conservation districts, and, for Portland and Multnomah County addresses, to the City's and County's district maps. CivicsOR never receives or stores either. Your browser remembers only your county and city, so the Engage guides can show local links.</p>
</div></section>

<main class="wrap narrow" style="padding-block: 40px 64px">
  <p class="term-note" id="term-note" hidden></p>
  <div class="list" id="results" aria-live="polite">
    <p class="empty">Your representatives will show up here.</p>
  </div>
  <p class="muted" style="margin-top: 24px">Not sure what to say once you have a name? Read <a href="guides/contact-your-representatives.html">how to contact the people who represent you</a>.</p>
</main>

''',
          title="Who represents me in Oregon? Find your district | CivicsOR",
          desc="Enter an Oregon street address to see every district you live in, your state legislators and members of Congress, and where to find city and county officials.",
          scripts=REPS_SCRIPTS,
          current="reps",
          alt="es/reps.html",
          skip=("#results", "Skip to results"),
          foot="State legislators come from Open States, a public roster built from the Oregon Legislature's member pages, and members of Congress from a public roster. Both are refreshed nightly. County links cover all 36 counties, and city links cover the official websites of 226 cities, from the Oregon Blue Book.",
          tail=f'''

<script src="local.js"></script>
<script src="districts.js"></script>
<script src="reps.js"></script>''')
print(len(ALL), "guides written")

site.page("legislature.html", body=f'''

<section class="hero"><div class="wrap">
  <p class="eyebrow light">Oregon Legislature</p>
  <h1>What the Legislature is hearing, day by day.</h1>
  <p class="lede">Every committee meeting at the Capitol, day by day. See which bills are up, which meetings take public testimony, and how to register before it closes.</p>
  <p class="small" id="session-note">The 2027 long session starts in January. Until then, these are interim committees, which meet during Legislative Days to study issues between sessions.</p>
</div></section>

<div class="wrap layout">
  <main class="main" id="hearings">
    <div class="heading">
      <h2 id="day-heading">Committee meetings</h2>
      <span id="day-count"></span>
    </div>
    <div class="chips days scroll" role="group" aria-label="Pick a day" id="days"></div>
    <div class="find">
      <label for="bill">Find a bill or a word</label>
      <input id="bill" type="search" placeholder="A bill number or a word: HB 2001, sentencing, rent" autocomplete="off">
    </div>
    <div class="topics-wrap" id="topics-wrap" hidden>
      <p class="topics-label" id="topics-label">Follow a topic</p>
      <div class="chips scroll" role="group" aria-labelledby="topics-label" id="topics"></div>
    </div>
    <div class="list" id="list" aria-live="polite"><p class="empty">Loading committee meetings…</p></div>
  </main>

  <aside class="side">
    <div class="card">
      <h2>What the agenda words mean</h2>
      <p><strong>Public hearing.</strong> The committee takes public testimony on the bill. This is your chance to speak, in person or remotely, or to send written testimony.</p>
      <p><strong>Work session.</strong> The committee discusses the bill and may vote on amendments and on sending it to the floor. There's usually no public testimony, but you can watch.</p>
      <p><strong>Informational meeting.</strong> A briefing for the committee from agencies, experts or invited guests. No votes.</p>
    </div>
    <div class="card">
      <h2>How to testify</h2>
      <ol class="tight">
        <li>Find the bill on a committee's agenda. Registration opens once a public hearing is scheduled.</li>
        <li>On the bill's OLIS page, choose <strong>Register to Testify</strong>, in person or remotely by video or phone. Registration closes 30 minutes before the meeting starts.</li>
        <li>Or choose <strong>Submit Testimony</strong> to send it in writing, up to 48 hours after the meeting's scheduled start.</li>
        <li>Keep it short: who you are, where you live, and how the bill would affect you.</li>
      </ol>
      <a class="link" href="https://www.oregonlegislature.gov/citizen_engagement/Pages/How-to-Testify.aspx" rel="noopener">How to testify, from the Legislature</a>
      <a class="link" href="guides/weigh-in-on-a-state-bill.html">How to weigh in on a bill</a>
      <a class="link" href="reps.html">Find your legislators</a>
    </div>
    <div class="card">
      <h2>Watch it live</h2>
      <p>Committee meetings and floor sessions stream live on OLIS, the Legislature's information system, and the recordings are kept. Open a committee's page and pick the meeting date.</p>
      <a class="link" href="https://olis.oregonlegislature.gov/liz/" rel="noopener">Open OLIS</a>
    </div>
    <div class="card">
      <h2>Get it on your phone</h2>
      <p>Subscribe once and every committee meeting shows up in the calendar app you already use.</p>
      <a class="link" href="data/ics/statewide.ics">Subscribe to Legislature committee meetings</a>
    </div>
  </aside>
</div>

''',
          title="Oregon Legislature committee schedule | CivicsOR",
          desc="Every Oregon Legislature committee meeting coming up, with the bills on each agenda, topic filters, and how to testify in person or remotely.",
          share="The Oregon Legislature, day by day",
          current="legislature",
          skip=("#hearings", "Skip to the meetings"),
          foot="Committee meetings, agendas and bill descriptions come from the Oregon Legislature's own public data service and are refreshed every night. <span id=\"updated\"></span> Topics are matched by keyword from the committee's name and each bill's description, so they're a guide, not an official category. Agendas change, so check the committee's page before you go.",
          tail=f'''

<script src="legislature.js"></script>''')


# ---------- About and Coverage ----------
site.page("about.html", body=f'''

<section class="hero"><div class="wrap">
  <p class="eyebrow light">About</p>
  <h1>About CivicsOR</h1>
  <p class="lede">One place to see what Oregon's public bodies are deciding, and how to take part.</p>
</div></section>

<main class="wrap guide-body" id="about" style="padding-block: 32px 64px; display: flex; flex-direction: column; gap: 16px; max-width: 760px">
<h2>Who runs it</h2>
<p>CivicsOR is a service of BarNone, Inc., an independent nonprofit. It is not a government website. It is not affiliated with any government agency, and it does not speak for any public office. It doesn't take sides on candidates, parties, bills or ballot measures.</p>

<h2>Where the meetings come from</h2>
<p>Every listing comes from a public body's own published calendar: city and county meeting portals, school district calendars, library schedules, regional governments like Metro, and the Oregon Legislature's committee schedule. Each night, CivicsOR reads those calendars and updates the site. Every meeting links back to the host's own page.</p>
<p>A few public bodies publish a standing schedule ("the second and fourth Tuesday at 10 a.m.") instead of a calendar. Those meetings are marked <strong>Regular schedule: confirm first</strong>, because they can be cancelled or moved without the change reaching us. When a standing schedule lands on a state holiday, we leave that date off.</p>

<h2>How current it is</h2>
<p>Listings refresh every night. If a calendar can't be reached, we keep showing what it listed last time and keep trying. The <a href="coverage.html">coverage page</a> shows every calendar we read and when each was last read successfully.</p>
<p><strong>Always confirm with the host before you go.</strong> Agendas, times and rooms change, sometimes the same day.</p>

<h2>What's not here yet</h2>
<p>Some public bodies only post PDFs, or don't post a calendar online at all. CivicsOR reads public meeting notices once a night with a reader that identifies itself, and keeps its requests light. Where a calendar can't be read, the site links to the body's own meeting page instead. The <a href="coverage.html">coverage page</a> lists what's included county by county. The calendar, the address lookup and five of the guides are also <a href="es/" hreflang="es" lang="es">en español</a>; more Spanish pages are planned.</p>

<h2>Found a mistake or a missing meeting?</h2>
<p><a class="link" href="mailto:{REPORT}?subject=CivicsOR%20correction">Report a correction</a></p>
<p class="muted">Email <a href="mailto:{REPORT}">{REPORT}</a>. Tell us what's wrong and where, and include a link to the right information if you have one.</p>

<h2 id="privacy">Privacy</h2>
<p>CivicsOR has no accounts or ads, and it uses Google Analytics to count visits. We don't sell or share information about visitors. The county you pick is saved only in your own browser. <a href="privacy.html">Read the privacy page</a>.</p>

<h2 id="accessibility">Accessibility</h2>
<p>We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.1, level AA. Pages work with a keyboard and screen readers, text meets contrast standards, and the site works on phones. If something gets in your way, please <a href="mailto:{REPORT}?subject=CivicsOR%20accessibility">tell us</a> and we'll fix it.</p>
</main>

''',
          title="About | CivicsOR",
          desc="Who runs CivicsOR, where its meeting listings come from, how current they are, and how to report a mistake.",
          current="",
          alt="es/about.html",
          skip=("#about", "Skip to the page"),
          foot="CivicsOR reads public calendars every night and links every meeting back to its host.")

site.page("coverage.html", body=f'''

<section class="hero"><div class="wrap">
  <p class="eyebrow light">Coverage</p>
  <h1>What the calendar covers</h1>
  <p class="lede" id="cov-summary">Loading…</p>
</div></section>

<main class="wrap" id="coverage" style="padding-block: 32px 64px; display: flex; flex-direction: column; gap: 12px; max-width: 860px">
  <p>Open a county to see the calendars we read there and when each one was last read. Where we can't read a county's calendars yet, we link to its own meetings page. Know a calendar we're missing? <a href="mailto:{REPORT}?subject=CivicsOR%20missing%20calendar">Tell us</a>.</p>
  <div id="cov-list" style="display: flex; flex-direction: column; gap: 12px"></div>
</main>

''',
          title="Coverage | CivicsOR",
          desc="Every public calendar CivicsOR reads each night, county by county, and when each was last read.",
          current="",
          skip=("#coverage", "Skip to the list"),
          foot="Calendars are read every night. When one can't be reached, the site keeps showing what it listed before.",
          tail=f'''
<script src="coverage.js"></script>''')


# ---------- Privacy ----------
PRIV_EN = """
  <h2>The short version</h2>
  <p>CivicsOR has no accounts or ads, and it uses Google Analytics to count visits. We don't sell or share information about visitors. We don't ask for your name, email or address.</p>
  <h2>Analytics</h2>
  <p>We use Google Analytics to count visits and see which pages people use. It uses cookies and doesn't store your IP address. We don't share the data or use it to target ads. To opt out, block cookies or use Google's <a href="https://tools.google.com/dlpage/gaoptout">opt-out add-on</a>.</p>
  <h2>What stays on your device</h2>
  <ul>
    <li><strong>Your county and city.</strong> When you pick them, your browser remembers them so the calendar opens there next time. That choice is stored only in your browser. Clearing your browser data removes it.</li>
    <li><strong>The app.</strong> If you add CivicsOR to your home screen, your device keeps a copy of the pages and the latest calendar so it works without a signal.</li>
  </ul>
  <h2>What leaves your device</h2>
  <ul>
    <li><strong>Address lookups.</strong> When you look up your representatives, your browser sends the address straight to the U.S. Census Bureau's public geocoder to find your districts. Your browser then sends only the map point the Census Bureau returns, not the address, to public map services run by the Oregon State Fire Marshal, the state's education agencies and the Oregon Department of Agriculture to find fire, education and conservation districts. For an address in Portland or Multnomah County, it also goes to the City of Portland's and Multnomah County's public maps to find your city council and county commissioner districts. Neither passes through us, and we never see or store them.</li>
    <li><strong>Hosting.</strong> The site is hosted on GitHub Pages. Like any web host, GitHub keeps standard server logs, such as IP addresses, for security. We don't get or use those logs.</li>
    <li><strong>Links you follow.</strong> Meeting details, agendas and guide sources open on government and other websites, which have their own privacy policies.</li>
    <li><strong>Problem reports.</strong> If you email us a correction, it goes to BarNone's inbox ({REPORT}). We use it only to fix the site.</li>
  </ul>
  <p class="muted">Updated December 2026. Questions: {REPORT}.</p>
"""
site.page("privacy.html", body=f'''
<main class="wrap narrow guide" id="privacy">
  <h1>Privacy</h1>
{PRIV_EN.format(REPORT=REPORT)}
</main>
''',
          title="Privacy | CivicsOR",
          desc="CivicsOR has no accounts or ads, and it uses Google Analytics to count visits.",
          current="",
          alt="es/privacy.html",
          skip=("#privacy", "Skip to content"),
          foot="CivicsOR is free to use and asks nothing of you.")
print("privacy pages written")


# ---------- Spanish (site/es/) ----------
# Same structure as the English pages. Pages in site/es/ use up="" for links
# inside /es/ and "../" (or "../../" for guides) for styles, scripts and data.
ES = SITE / "es"
(ES / "guides").mkdir(parents=True, exist_ok=True)
for slug, g in guides_or_es.G.items():
    assert slug in ALL, slug  # every Spanish guide has an English twin
    site.guide(slug, g, lang="es", alt="../../guides/" + slug + ".html")

ES_SECTIONS = [
    ("Empiece aquí", [
        ("reps.html", "Quién le representa", "Escriba su dirección para ver a sus legisladores estatales, sus miembros del Congreso, y su ciudad y su condado."),
        ("guides/contact-your-representatives.html", None, "Cómo escoger la oficina correcta y escribir un mensaje que sí se lea."),
        ("guides/voting-in-oregon.html", None, "Quién puede votar, cómo registrarse, cómo devolver su boleta a tiempo y cómo votar después de una condena."),
    ]),
    ("Su ciudad y su condado", [
        ("guides/speak-at-a-public-meeting.html", None, "Lo que la Ley de Reuniones Públicas de Oregon le garantiza, lo que no, y cómo aprovechar dos minutos."),
        ("guides/public-records-requests.html", None, "Cómo pedir correos, contratos e informes, cuánto cuesta, los plazos y qué hacer si le dicen que no."),
        ("guides/your-school-board.html", None, "Qué deciden las juntas escolares, las elecciones de mayo y cómo hacerse escuchar o postularse."),
    ]),
]
es_blocks, es_listed = [], set()
for i, (heading, items) in enumerate(ES_SECTIONS):
    style = ' style="margin-top: 20px"' if i else ""
    rows = []
    for href, label, blurb in items:
        if href.startswith("guides/"):
            slug = href[7:-5]
            es_listed.add(slug)
            label = label or guides_or_es.G[slug]["title"]
        rows.append(f'    <li><a href="{href}">{html.escape(label)}<span>{html.escape(blurb)}</span></a></li>')
    es_blocks.append(f'  <h2{style}>{heading}</h2>\n  <ul class="guide-links">\n' + "\n".join(rows) + "\n  </ul>")
assert es_listed == set(guides_or_es.G), (es_listed ^ set(guides_or_es.G))
site.page("es/engage.html", body=f'''

<section class="hero plain"><div class="wrap">
  <h1>Participe: cómo tomar parte, desde su cuadra hasta el Congreso.</h1>
  <p class="lede">Guías en lenguaje sencillo sobre cómo funciona el gobierno en Oregon y dónde puede participar usted. Cada guía cita sus fuentes para que usted pueda verificarlas. Muchas de las páginas oficiales que citamos están solo en inglés.</p>
</div></section>

<main class="wrap" id="guides" style="padding-block: 32px 64px; display: flex; flex-direction: column; gap: 20px">
{chr(10).join(chr(10) + b if i else b for i, b in enumerate(es_blocks))}
  <p class="muted">Estas son las primeras guías en español. Las demás, sobre la Legislatura, el gobierno local, las iniciativas, las cortes y más, todavía están en inglés: <a href="../engage.html" hreflang="en">todas las guías (en inglés)</a>.</p>
</main>

''',
          title="Participe | CivicsOR",
          desc="Guías en lenguaje sencillo sobre cómo funciona el gobierno en Oregon y dónde puede participar usted.",
          current="engage",
          alt="../engage.html",
          skip=("#guides", "Ir a las guías"),
          foot="Las guías están escritas en lenguaje sencillo, citan sus fuentes y funcionan con lectores de pantalla.")

site.page("es/index.html", body=f'''

<section class="hero"><div class="wrap">
  <p class="eyebrow light">Calendario comunitario</p>
  <h1>Entérese de lo que su comunidad decide esta semana.</h1>
  <p class="lede">Concejos municipales, comisionados del condado, audiencias públicas y la Legislatura, de todo Oregon, en un solo calendario. Elija dónde vive y le mostraremos lo que hay cerca.</p>
  <form class="search" id="search">
    <div class="field">
      <label for="county">Condado</label>
      <select id="county"><option value="">Elija su condado</option></select>
    </div>
    <div class="field">
      <label for="city">Ciudad</label>
      <select id="city" disabled><option value="">Primero elija un condado</option></select>
    </div>
  </form>
  <p class="small"><span id="coverage">Reuniones de todo Oregon, con enlaces a la página de cada condado cuando todavía no podemos leer su calendario.</span> No necesita cuenta, y su elección se guarda solo en su navegador.</p>
</div></section>

<div class="wrap layout">
  <main class="main" id="events">
    <div class="heading">
      <h2 id="heading">Próximas reuniones en todo Oregon</h2>
      <span id="range"></span>
    </div>
    <p class="muted" id="place-msg" role="status" hidden></p>
    <p class="muted">Los nombres de las reuniones y las agendas vienen de cada entidad y están en inglés.</p>
    <div class="find">
      <label for="q">Buscar reuniones y agendas (escriba en inglés)</label>
      <input id="q" type="search" placeholder="Pruebe zoning, library, budget, schools" autocomplete="off">
    </div>
    <div class="chips" role="group" aria-label="Filtrar por tipo" id="chips"></div>
    <div class="list" id="list" aria-live="polite"><p class="empty">Cargando reuniones…</p></div>
    <button class="more" id="more" type="button" hidden>Mostrar dos semanas más</button>
  </main>

  <aside class="side">
    <div class="card">
      <h2>En su teléfono</h2>
      <p id="subscribe-text">Suscríbase una vez y estas reuniones aparecerán en la aplicación de calendario que ya usa.</p>
      <a class="link" id="subscribe" href="../data/ics/statewide.ics">Suscribirse a las reuniones de comités de la Legislatura de Oregon</a>
      <p style="margin-top: 14px">¿Quiere saber cuándo cambia algo? El <a id="feed" href="../data/feeds/statewide.xml">canal de novedades</a> muestra reuniones nuevas, agendas recién publicadas y cancelaciones. Agréguelo a un lector de noticias (feed reader), o a un servicio gratuito que lo envíe por correo electrónico.</p>
    </div>
    <div class="card" id="app-tip">
      <h2>Úselo como aplicación</h2>
      <p>Agregue CivicsOR a su pantalla de inicio y se abrirá como una aplicación, incluso sin señal. En iPhone, toque Compartir y luego <strong>Agregar a pantalla de inicio</strong>. En Android, toque el menú y luego <strong>Instalar aplicación</strong> o <strong>Agregar a la pantalla principal</strong>.</p>
    </div>
    <div class="card">
      <h2>Dos zonas horarias</h2>
      <p>Cada reunión aparece en su hora local: hora del Pacífico para casi todo Oregon, hora de la Montaña para la mayor parte del condado de Malheur.</p>
    </div>
    <div class="card">
      <h2>La Legislatura, día a día</h2>
      <p>Las audiencias de los comités, con sus agendas, y cómo inscribirse para testificar en persona o a distancia. La sesión larga de 2027 empieza en enero.</p>
      <a class="link" href="../legislature.html" hreflang="en">Vea lo que viene en el Capitolio (en inglés)</a>
    </div>
    <div class="card warm">
      <span class="eyebrow">Participe</span>
      <h2>¿Primera vez en una reunión pública?</h2>
      <p>Lo que la ley de Oregon le permite, qué decir en dos minutos y qué pasa después de hablar.</p>
      <a class="link" href="guides/speak-at-a-public-meeting.html">Leer la guía</a>
    </div>
  </aside>
</div>

''',
          title="Participe en Oregon | CivicsOR",
          desc="Vea lo que deciden esta semana su concejo municipal, los comisionados del condado, Metro y la Legislatura de Oregon, y cómo hacerse escuchar.",
          share="Participe en Oregon: lo que su comunidad decide esta semana",
          current="calendar",
          alt="../",
          skip=("#events", "Ir a las reuniones"),
          foot='Las reuniones vienen directamente de los calendarios públicos de cada agencia y se actualizan cada noche. <span id="updated"></span> Los horarios cambian, así que confirme con la entidad antes de ir.',
          tail=f'''

<script src="../app.js"></script>''')

site.page("es/reps.html", body=f'''

<section class="hero"><div class="wrap">
  <h1>Encuentre quién le representa.</h1>
  <p class="lede">Escriba una dirección de Oregon para ver todos los distritos donde vive, desde el Congreso hasta su distrito de bomberos, además de su senador o senadora estatal, su representante estatal y sus miembros del Congreso, y cómo comunicarse con ellos.</p>
  <form class="search" id="lookup">
    <div class="field wide">
      <label for="address">Dirección</label>
      <input id="address" name="address" type="text" autocomplete="street-address" placeholder="900 Court St NE, Salem">
    </div>
    <button class="btn" type="submit">Buscar</button>
  </form>
  <p class="small">Su navegador envía la dirección al servicio de búsqueda de direcciones de la Oficina del Censo de EE. UU. para encontrar sus distritos. Solo el punto en el mapa que devuelve, no su dirección, va a los mapas públicos del estado para encontrar sus distritos de bomberos, de educación y de conservación, y, para las direcciones de Portland y del condado de Multnomah, a los mapas de distritos de la Ciudad y del Condado. CivicsOR nunca recibe ni guarda ninguno de los dos. Su navegador recuerda solo su condado y su ciudad, para que las guías puedan mostrar enlaces locales.</p>
</div></section>

<main class="wrap narrow" style="padding-block: 40px 64px">
  <p class="term-note" id="term-note" hidden></p>
  <div class="list" id="results" aria-live="polite">
    <p class="empty">Sus representantes aparecerán aquí.</p>
  </div>
  <p class="muted" style="margin-top: 24px">¿No sabe qué decir cuando ya tiene un nombre? Lea <a href="guides/contact-your-representatives.html">cómo comunicarse con quienes le representan</a>.</p>
</main>

''',
          title="Quién le representa | CivicsOR",
          desc="Escriba una dirección de Oregon para ver todos sus distritos, sus legisladores estatales y miembros del Congreso, y dónde encontrar a su ciudad y su condado.",
          scripts=REPS_SCRIPTS,
          current="reps",
          alt="../reps.html",
          skip=("#results", "Ir a los resultados"),
          foot="Los legisladores estatales vienen de Open States, una lista pública basada en las páginas de miembros de la Legislatura de Oregon, y los miembros del Congreso de una lista pública. Ambas se actualizan cada noche. Los enlaces de condados cubren los 36 condados, y los de ciudades cubren los sitios web oficiales de 226 ciudades, según el Oregon Blue Book. Los sitios enlazados están en inglés.",
          tail=f'''

<script src="../local.js"></script>
<script src="../districts.js"></script>
<script src="../reps.js"></script>''')

ABOUT_ES = """
<h2>Quién lo administra</h2>
<p>CivicsOR es un servicio de BarNone, Inc., una organización independiente sin fines de lucro. No es un sitio de gobierno. No está afiliado a ninguna agencia de gobierno y no habla en nombre de ningún cargo público. No toma partido sobre candidatos, partidos, proyectos de ley ni medidas en la boleta.</p>

<h2>De dónde vienen las reuniones</h2>
<p>Cada reunión viene del calendario que publica la propia entidad pública: los portales de reuniones de ciudades y condados, los calendarios de los distritos escolares, los programas de las bibliotecas, gobiernos regionales como Metro y el calendario de comités de la Legislatura de Oregon. Cada noche, CivicsOR lee esos calendarios y actualiza el sitio. Cada reunión tiene un enlace a la página de la entidad.</p>
<p>Algunas entidades publican un calendario fijo ("el segundo y el cuarto martes a las 10 a. m.") en lugar de un calendario de reuniones. Esas reuniones se marcan como <strong>Reunión habitual</strong>, porque se pueden cancelar o mover sin que nos llegue el cambio, así que confirme antes de ir. Cuando un calendario fijo cae en un día feriado del estado, no mostramos esa fecha.</p>

<h2>Qué tan actualizado está</h2>
<p>Las reuniones se actualizan cada noche. Si no podemos abrir un calendario, seguimos mostrando lo que tenía la última vez y lo seguimos intentando. La <a href="../coverage.html" hreflang="en">página de cobertura (en inglés)</a> muestra cada calendario que leemos y cuándo lo leímos bien por última vez.</p>
<p><strong>Siempre confirme con la entidad antes de ir.</strong> Las agendas, los horarios y las salas cambian, a veces el mismo día. Los nombres de las reuniones y las agendas vienen de cada entidad y están en inglés.</p>

<h2>Lo que todavía no está aquí</h2>
<p>Algunas entidades públicas solo publican archivos PDF, o no publican ningún calendario en línea. CivicsOR lee los avisos de reuniones públicas una vez por noche con un lector que se identifica, y hace pocas solicitudes. Donde no se puede leer un calendario, el sitio tiene un enlace a la página de reuniones de esa entidad. La <a href="../coverage.html" hreflang="en">página de cobertura (en inglés)</a> muestra lo que se incluye, condado por condado.</p>

<h2>Sobre esta traducción</h2>
<p>En español están el calendario, la búsqueda de representantes, esta página, la página de privacidad y cinco guías: <a href="guides/contact-your-representatives.html">cómo comunicarse con quienes le representan</a>, <a href="guides/voting-in-oregon.html">votar en Oregon</a>, <a href="guides/speak-at-a-public-meeting.html">cómo hablar en una reunión pública</a>, <a href="guides/public-records-requests.html">cómo pedir registros públicos</a> y <a href="guides/your-school-board.html">su junta escolar</a>. Las demás guías y las páginas de la Legislatura y de cobertura todavía están en inglés.</p>

<h2>¿Encontró un error o falta una reunión?</h2>
<p><a class="link" href="mailto:{REPORT}?subject=CivicsOR%3A%20correcci%C3%B3n">Reportar una corrección</a></p>
<p class="muted">Escriba a <a href="mailto:{REPORT}">{REPORT}</a>. Díganos qué está mal y dónde, e incluya un enlace a la información correcta si lo tiene. Puede escribir en español.</p>

<h2 id="privacidad">Privacidad</h2>
<p>CivicsOR no tiene cuentas ni anuncios, y usa Google Analytics para contar las visitas. No vendemos ni compartimos información sobre sus visitantes. El condado que usted elige se guarda solo en su propio navegador. <a href="privacy.html">Lea la página de privacidad</a>.</p>

<h2 id="accesibilidad">Accesibilidad</h2>
<p>Buscamos cumplir con las Pautas de Accesibilidad para el Contenido Web (WCAG) 2.1, nivel AA. Las páginas funcionan con teclado y con lectores de pantalla, el texto cumple con los estándares de contraste y el sitio funciona en teléfonos. Si algo le impide usar el sitio, por favor <a href="mailto:{REPORT}?subject=CivicsOR%3A%20accesibilidad">díganoslo</a> y lo corregiremos.</p>
"""
site.page("es/about.html", body=f'''

<section class="hero"><div class="wrap">
  <p class="eyebrow light">Acerca de</p>
  <h1>Acerca de CivicsOR</h1>
  <p class="lede">Un solo lugar para ver lo que deciden las entidades públicas de Oregon y cómo participar.</p>
</div></section>

<main class="wrap guide-body" id="about" style="padding-block: 32px 64px; display: flex; flex-direction: column; gap: 16px; max-width: 760px">
{ABOUT_ES.strip(chr(10)).format(REPORT=REPORT)}
</main>

''',
          title="Acerca de CivicsOR | CivicsOR",
          desc="Quién administra CivicsOR, de dónde vienen las reuniones, qué tan actualizadas están y cómo reportar un error.",
          current="",
          alt="../about.html",
          skip=("#about", "Ir al contenido"),
          foot="CivicsOR lee calendarios públicos cada noche y enlaza cada reunión con la página de su entidad.")

PRIV_ES = """
  <h2>En resumen</h2>
  <p>CivicsOR no tiene cuentas ni anuncios, y usa Google Analytics para contar las visitas. No vendemos ni compartimos información sobre sus visitantes. No le pedimos su nombre, correo ni dirección.</p>
  <h2>Analítica</h2>
  <p>Usamos Google Analytics para contar las visitas y ver qué páginas se usan. Usa cookies y no guarda su dirección IP. No compartimos los datos ni los usamos para publicidad dirigida. Para evitarlo, bloquee las cookies o use el <a href="https://tools.google.com/dlpage/gaoptout?hl=es">complemento de inhabilitación de Google</a>.</p>
  <h2>Lo que se queda en su dispositivo</h2>
  <ul>
    <li><strong>Su condado y ciudad.</strong> Cuando los elige, su navegador los recuerda para que el calendario abra allí la próxima vez. Esa elección se guarda solo en su navegador. Si borra los datos de su navegador, se borra.</li>
    <li><strong>La aplicación.</strong> Si agrega CivicsOR a su pantalla de inicio, su dispositivo guarda una copia de las páginas y del calendario más reciente para que funcione sin señal.</li>
  </ul>
  <h2>Lo que sale de su dispositivo</h2>
  <ul>
    <li><strong>Búsqueda por dirección.</strong> Cuando busca a sus representantes, su navegador envía la dirección directamente al servicio público de búsqueda de direcciones (geocoder) de la Oficina del Censo de EE. UU. para encontrar sus distritos. Después, su navegador envía solo el punto en el mapa que devuelve la Oficina del Censo, no la dirección, a los servicios públicos de mapas de la Oficina del Jefe de Bomberos del Estado de Oregon (Oregon State Fire Marshal), de las agencias de educación del estado y del Departamento de Agricultura de Oregon, para encontrar los distritos de bomberos, de educación y de conservación. Si la dirección está en Portland o en el condado de Multnomah, el punto también va a los mapas públicos de la Ciudad de Portland y del Condado de Multnomah, para encontrar sus distritos del concejo municipal y de comisionados del condado. Ni la dirección ni el punto pasan por nosotros, y nunca los vemos ni los guardamos.</li>
    <li><strong>Alojamiento.</strong> El sitio está en GitHub Pages. Como cualquier servidor web, GitHub guarda registros estándar, como direcciones IP, por seguridad. Nosotros no recibimos ni usamos esos registros.</li>
    <li><strong>Enlaces.</strong> Los detalles de reuniones, agendas y fuentes abren en sitios de gobierno y otros sitios, que tienen sus propias políticas de privacidad.</li>
    <li><strong>Reportes de problemas.</strong> Si nos envía una corrección por correo, llega a la bandeja de BarNone ({REPORT}). Solo la usamos para corregir el sitio.</li>
  </ul>
  <p class="muted">Actualizado en diciembre de 2026. Preguntas: {REPORT}.</p>
"""
site.page("es/privacy.html", body=f'''
<main class="wrap narrow guide" id="privacy">
  <h1>Privacidad</h1>
{PRIV_ES.format(REPORT=REPORT)}
</main>
''',
          title="Privacidad | CivicsOR",
          desc="CivicsOR no tiene cuentas ni anuncios, y usa Google Analytics para contar las visitas. No vendemos ni compartimos información sobre sus visitantes. Lo que se queda en su dispositivo y lo que sale de él.",
          current="",
          alt="../privacy.html",
          skip=("#privacy", "Ir al contenido"),
          foot="CivicsOR es gratis y no le pide nada.")
print("Spanish pages written:", len(guides_or_es.G) + 5)


site.finish("A free calendar of what Oregon's city councils, county boards, Metro and the Legislature are deciding, with plain-language guides to taking part.",
            "Un calendario gratuito de lo que deciden los concejos municipales, las juntas de condado, Metro y la Legislatura "
            "de Oregon, con guías en lenguaje sencillo para participar.")
