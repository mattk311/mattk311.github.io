#!/usr/bin/env python3
"""Write the static hub pages. The published site itself has no build step."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://mattk311.github.io"
ADSENSE = """<meta name="google-adsense-account" content="ca-pub-2660467078967874">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2660467078967874" crossorigin="anonymous"></script>"""

NAV = [
    ("/", "Home", "home"),
    ("/guides.html", "Guides", "guides"),
    ("/devlog.html", "Devlog", "devlog"),
    ("/about.html", "About", "about"),
    ("/contact.html", "Contact", "contact"),
]


def chrome(page_id, title, description, canonical, body, ads=True, og_type="website"):
    nav = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == page_id else ""
        nav.append(f'<li><a href="{href}"{current}>{label}</a></li>')
    ads_tags = ADSENSE if ads else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og-card.png">
<meta name="twitter:card" content="summary_large_image">
{ads_tags}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/site.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/"><img src="/assets/logo.svg" width="34" height="34" alt=""> Street Brawler Hub</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="site-nav" id="site-nav" aria-label="Primary">
      <ul>
        {''.join(nav)}
        <li><a href="/street-brawler/">Play Street Brawler</a></li>
        <li><a href="/street-brawler/wrestling/">Play Ring Brawl</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="content">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <h2>Street Brawler Hub</h2>
      <p>Original browser arcade games by Matt Kennedy and Techgration LLC. Play in a desktop browser or on Android. Progress stays on your device.</p>
    </div>
    <div>
      <h2>Play</h2>
      <ul>
        <li><a href="/street-brawler/">Street Brawler</a></li>
        <li><a href="/street-brawler/wrestling/">Ring Brawl</a></li>
        <li><a href="/guides.html">Guides</a></li>
        <li><a href="/devlog.html">Devlog</a></li>
      </ul>
    </div>
    <div>
      <h2>Site</h2>
      <ul>
        <li><a href="/about.html">About</a></li>
        <li><a href="/privacy.html">Privacy Policy</a></li>
        <li><a href="/contact.html">Contact</a></li>
        <li><a href="https://github.com/mattk311/street-brawler">Game source on GitHub</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap legal">
    <p>© 2026 Matt Kennedy / Techgration LLC. Street Brawler and Ring Brawl are original games inspired by classic beat-’em-ups. Contact: <a href="mailto:matt.kennedy.dev@gmail.com">matt.kennedy.dev@gmail.com</a>.</p>
  </div>
</footer>
<script src="/js/nav.js"></script>
</body>
</html>
"""


def write(path, html):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print("wrote", path)


PAGES = {}

PAGES["index.html"] = chrome(
    "home",
    "Street Brawler & Ring Brawl — Browser Arcade Games by Matt Kennedy",
    "Play Street Brawler and Ring Brawl, read original guides, and follow the developer log for these retro browser beat-’em-ups.",
    f"{SITE}/",
    """
  <div class="wrap">
    <section class="hero">
      <div class="hero-copy">
        <p class="kicker">Browser arcade hub</p>
        <h1>Street Brawler &amp; Ring Brawl</h1>
        <p class="lede">Two original beat-’em-ups you can play in a browser or on Android. Street Brawler is a side-scrolling turf war through seven city maps. Ring Brawl keeps the same fists, kicks, and grabs inside one raised wrestling ring.</p>
        <p>This site is the publisher home for those games. It explains how they play, how they were built, and how to reach the developer. The games themselves open from the Play links on this page. No account is required.</p>
        <div class="hero-actions">
          <a class="btn btn-play" href="/street-brawler/">Play Street Brawler</a>
          <a class="btn btn-alt" href="/street-brawler/wrestling/">Play Ring Brawl</a>
        </div>
      </div>
      <div class="hero-side">
        <article class="game-card">
          <h2>Street Brawler</h2>
          <p>A 16-bit-style street brawler inspired by classic NES games such as River City Ransom. Walk seven connected maps, fight a boss on each turf, spend coins in shops, and unlock later fighters as you go.</p>
          <a class="btn btn-play" href="/street-brawler/">Play Now</a>
        </article>
        <article class="game-card">
          <h2>Ring Brawl</h2>
          <p>An arcade wrestling brawler in a single ring. Survival cycles Street Punk, Frat Boy, and Bruiser until you fall. Normal is a 10-fight ladder that ends with the Titan Crown.</p>
          <a class="btn btn-play" href="/street-brawler/wrestling/">Play Now</a>
        </article>
      </div>
    </section>

    <section class="section">
      <h2>What you can do here</h2>
      <div class="grid-3">
        <article class="card">
          <h3>Play immediately</h3>
          <p>Both games run as HTML5 Canvas titles. On a computer, use the keyboard. On a phone, use the on-screen pad. After the first visit, each game can cache itself for offline play.</p>
        </article>
        <article class="card">
          <h3>Learn the fights</h3>
          <p>The guides cover spacing, crowd control, ring positioning, and the difference between Survival and the Titan Crown ladder. They are written from the actual game rules, not from invented stats.</p>
        </article>
        <article class="card">
          <h3>Read the build notes</h3>
          <p>The devlog covers the Canvas loop, Android packaging, mode design, and the automated tests that run in CI for both games.</p>
        </article>
      </div>
    </section>

    <section class="section">
      <h2>Gameplay overview</h2>
      <div class="grid-2">
        <article class="panel">
          <h3>Street Brawler</h3>
          <p>You pick a fighter and walk a belt-scrolling city: Downtown, Riverside Park, Back Alley, Harbor Docks, Neon Mall, Subway, and Gang Hideout. Regular gangs mix Street Punks, Frat Boys, and Bruisers. Each map ends with a named boss, from Nunchuck Nick through The Titan.</p>
          <p>Combat is punch, kick, jump, grab, throw, and a RAGE meter. Double-tap left or right to run. Weapons appear on later maps, and some bosses drop theirs when they fall. Coins buy shop upgrades and, later, extra fighters. Map 1 is the short warm-up. Survival mode and Winter Street sit on the same engine for players who want a different pace.</p>
        </article>
        <article class="panel">
          <h3>Ring Brawl</h3>
          <p>Ring Brawl reuses the Street Brawler combat language and puts it in one ring. Chairs and bats sit at the corners. The title screen offers two modes. Survival sends a repeating card of Street Punk, Frat Boy, and Bruiser. Each win starts the next match. The run ends when you are knocked out.</p>
          <p>Normal is a ten-fight card. The first three opponents are those same gang types with rising health. Fights four through ten are the Street Brawler bosses, finishing with The Titan. Title matches award the Alley Belt, Rumble Belt, Main Event Belt, and finally the Titan Crown. A loss costs the belt you hold and drops you back three fights.</p>
        </article>
      </div>
    </section>

    <section class="section">
      <h2>Why retro browser brawlers still work</h2>
      <article class="panel">
        <p>Classic beat-’em-ups asked for a short set of verbs and a readable crowd. You walked, lined up a punch, and decided whether to grab or back off. That loop still fits a browser tab. There is no launcher, no long install, and no need to remember a modern combo list before the first fight.</p>
        <p>These games keep that contract. The screen shows who is winding up. Armed thugs flash a warning. Bosses telegraph heavier attacks. The fun is in spacing and timing, then in learning a second fighter whose reach or speed changes the same street. A browser game can also pause cleanly: close the tab, come back later, and the save is still on the device.</p>
        <p>The longer design notes live in the <a href="/guides/nes-brawler-design.html">classic NES brawler breakdown</a>. The practical controls live in the <a href="/guides/desktop-android-play.html">desktop and Android play guide</a>.</p>
      </article>
    </section>

    <section class="section">
      <h2>Featured guides</h2>
      <div class="card-grid">
        <article class="card">
          <h3>Street Brawler Beginner’s Guide</h3>
          <p>Spacing, crowd control, grabs, and how to survive a map without burning every coin on the first shop visit.</p>
          <a class="more" href="/guides/street-brawler-beginners.html">Read the guide</a>
        </article>
        <article class="card">
          <h3>Ring Brawl Mode Guide</h3>
          <p>Survival versus the ten-fight Normal ladder, title matches, and how to keep the Titan Crown in reach.</p>
          <a class="more" href="/guides/ring-brawl-modes.html">Read the guide</a>
        </article>
        <article class="card">
          <h3>Desktop &amp; Android Play</h3>
          <p>Keyboard maps, touch controls, fullscreen, and installing the games as progressive web apps.</p>
          <a class="more" href="/guides/desktop-android-play.html">Read the guide</a>
        </article>
      </div>
      <p><a href="/guides.html">See all guides</a></p>
    </section>

    <section class="section">
      <h2>Recent devlog highlights</h2>
      <div class="card-grid">
        <article class="card">
          <h3>Browser and Android</h3>
          <p>How the Canvas loop, responsive layout, service worker, and Digital Asset Links fit together for a game that starts as a URL.</p>
          <a class="more" href="/devlog/browser-android.html">Read the article</a>
        </article>
        <article class="card">
          <h3>Ring Brawl modes</h3>
          <p>Why Survival is an endless card and Normal is a structured tournament with belts and a setback on defeat.</p>
          <a class="more" href="/devlog/ring-brawl-modes.html">Read the article</a>
        </article>
        <article class="card">
          <h3>Automated tests and CI</h3>
          <p>Why browser games still need logic tests, and how the Street Brawler repository runs those suites on every push.</p>
          <a class="more" href="/devlog/automated-tests.html">Read the article</a>
        </article>
      </div>
      <p><a href="/devlog.html">See the full devlog</a></p>
    </section>
  </div>
""",
)

print("partial generator loaded")
# The rest of the pages are appended below by the same process when this file is completed.
