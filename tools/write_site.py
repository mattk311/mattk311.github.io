#!/usr/bin/env python3
"""Generate the static hub HTML. Output is plain files GitHub Pages can serve."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_pages import SITE, chrome, write

# Importing build_pages already defined PAGES["index.html"] via module load? 
# build_pages currently only stores index in PAGES and prints. We'll write index from that dict if present.
import build_pages

write("index.html", build_pages.PAGES["index.html"])


def article(page_id, title, description, path, crumbs, heading, meta, body, ads=True):
    crumb_html = " / ".join(
        f'<a href="{href}">{label}</a>' if href else label for href, label in crumbs
    )
    html_body = f"""
  <div class="wrap">
    <p class="breadcrumbs">{crumb_html}</p>
    <article class="prose">
      <p class="kicker">{meta}</p>
      <h1>{heading}</h1>
      {body}
    </article>
  </div>
"""
    write(
        path,
        chrome(
            page_id,
            title,
            description,
            f"{SITE}/{path}",
            html_body,
            ads=ads,
            og_type="article",
        ),
    )


write(
    "guides.html",
    chrome(
        "guides",
        "Guides — Street Brawler & Ring Brawl",
        "Original long-form guides for Street Brawler, Ring Brawl, classic beat-’em-up design, and playing browser arcade games on desktop and Android.",
        f"{SITE}/guides.html",
        """
  <div class="wrap">
    <section class="hero-copy">
      <p class="kicker">Player guides</p>
      <h1>Guides for the street and the ring</h1>
      <p class="lede">These articles explain how the two games actually play. They cover movement, crowd control, the Ring Brawl modes, the design ideas behind classic NES brawlers, and the practical differences between keyboard and touch play.</p>
      <p>Each guide is written for someone who has opened the game once and wants a clearer plan for the next run. None of them invent player counts, rankings, or hidden codes that the games do not contain.</p>
      <p>Start with the beginner’s guide if punch timing still feels new. Use the Ring Brawl mode guide when you already know the buttons and want a plan for Survival or the Titan Crown. The design breakdown is for players who want to know why the street has depth, shops, and readable wind-ups. The device guide is the right page if the fight is fine and the controls or saves are not.</p>
    </section>
    <section class="section card-grid">
      <article class="card">
        <h2>Street Brawler Beginner’s Guide</h2>
        <p>Core beat-’em-up fundamentals: spacing, crowd control, movement, grabs, and surviving a full map without wasting the first shop visit.</p>
        <a class="more" href="/guides/street-brawler-beginners.html">Read the beginner’s guide</a>
      </article>
      <article class="card">
        <h2>Ring Brawl Mode Guide</h2>
        <p>Survival versus the ten-fight Normal ladder, how to read opponent patterns, where to stand in the ring, and what it takes to win the Titan Crown.</p>
        <a class="more" href="/guides/ring-brawl-modes.html">Read the mode guide</a>
      </article>
      <article class="card">
        <h2>Classic NES Brawler Design</h2>
        <p>What made 8-bit and 16-bit beat-’em-ups such as River City Ransom readable and replayable, and how those lessons carry into a modern browser game.</p>
        <a class="more" href="/guides/nes-brawler-design.html">Read the design breakdown</a>
      </article>
      <article class="card">
        <h2>Desktop &amp; Android Play</h2>
        <p>Keyboard versus touch, fullscreen and PWA install, landscape play, and how local saves work when you switch devices.</p>
        <a class="more" href="/guides/desktop-android-play.html">Read the play guide</a>
      </article>
    </section>
  </div>
""",
    ),
)

write(
    "devlog.html",
    chrome(
        "devlog",
        "Devlog — Street Brawler & Ring Brawl",
        "Developer log articles about building Street Brawler and Ring Brawl: Canvas, Android, mode design, and automated tests.",
        f"{SITE}/devlog.html",
        """
  <div class="wrap">
    <section class="hero-copy">
      <p class="kicker">Developer log</p>
      <h1>Notes from building the games</h1>
      <p class="lede">These articles describe real engineering choices behind Street Brawler and Ring Brawl. They are written by the publisher of this site, Matt Kennedy of Techgration LLC, and they stay close to the code that ships in the public game repository.</p>
      <p>The games are HTML5 Canvas titles hosted on this domain. The source, tests, and Android project live at <a href="https://github.com/mattk311/street-brawler">github.com/mattk311/street-brawler</a>.</p>
      <p>The three articles below are the current set. The first is about shipping one Canvas game to browsers and Android. The second is about why Ring Brawl needed two modes. The third is about the automated tests that keep both games honest after a shared combat change. Player strategy lives in the guides, not here.</p>
    </section>
    <section class="section card-grid">
      <article class="card">
        <h2>Bringing retro beat-’em-ups to the browser and Android</h2>
        <p>The Canvas loop, responsive layout, service workers, Digital Asset Links, and why the Android app now hosts the same web game in a WebView.</p>
        <a class="more" href="/devlog/browser-android.html">Read the article</a>
      </article>
      <article class="card">
        <h2>Designing Survival and Normal modes for Ring Brawl</h2>
        <p>How an endless cycling card and a ten-fight Titan Crown tournament ask for different pacing, risk, and recovery.</p>
        <a class="more" href="/devlog/ring-brawl-modes.html">Read the article</a>
      </article>
      <article class="card">
        <h2>Adding automated tests and CI to browser games</h2>
        <p>Why game-logic tests catch regressions across both titles, and how GitHub Actions runs those suites on every push.</p>
        <a class="more" href="/devlog/automated-tests.html">Read the article</a>
      </article>
    </section>
  </div>
""",
    ),
)

article(
    "guides",
    "Street Brawler Beginner’s Guide",
    "A practical beginner’s guide to Street Brawler: spacing, crowd control, movement, grabs, shops, and surviving the seven maps.",
    "guides/street-brawler-beginners.html",
    [("/guides.html", "Guides"), (None, "Street Brawler Beginner’s Guide")],
    "Street Brawler Beginner’s Guide",
    "Guide · Street Brawler",
    """
      <p class="lede">Street Brawler is a side-scrolling beat-’em-up. You walk a city street, keep a small crowd in front of you, and knock fighters down before they surround you. This guide covers the habits that matter on the first few maps and still matter when the bosses get heavier.</p>
      <p>Play the game at <a href="/street-brawler/">mattk311.github.io/street-brawler/</a>. On a keyboard, move with the arrow keys or WASD. Punch with Z, J, or Enter. Kick with X or K. Jump with C, L, or Space. Rage with V or B. Mute with M. On a phone, the analog-style D-pad and the Punch, Kick, Jump, and Rage buttons do the same jobs.</p>

      <h2>Start with one fighter and learn the street</h2>
      <p>The free starters are Ricky the all-rounder, Big Tony the pro wrestler, Officer Dex the cop, and Kai the karate expert. Ricky is the cleanest first pick because punch, kick, and grab all behave in the expected way. Big Tony hits harder and grabs more easily, but he walks and jumps more slowly. Kai is fast and can stun or trip depending on whether you hold up or down with a kick. Dex brings a baton and a limited gun. You can finish the city with any of them. Switching fighters later is easier once you already know how a crowd moves.</p>
      <p>Map 1, Downtown, is the short warm-up. Use it to feel walk speed, jump height, and how long a punch takes to recover. Do not spend the whole first visit shopping. Learn to clear a small group, pick up coins, and reach the boss with health left.</p>

      <h2>Spacing is the whole game</h2>
      <p>A punch only helps if it lands. Stand just outside the enemy’s reach, step in, strike, and step out. If you stand in the middle of three thugs, someone will hit you from the side you are not watching. The useful picture is a short line: you on one end, the nearest enemy in punch range, and everyone else a step farther away.</p>
      <p>Watch the wind-up. Regular gang members pause before they swing. Armed thugs flash a red exclamation mark, and gun users also show an aim line. That flash is your cue to jump, back up, or interrupt with a faster attack. Walking into a punch because you wanted one more hit is how early lives disappear.</p>
      <p>Depth matters as much as left and right. The street has a near edge and a far edge. If an enemy is on a different lane, your punch can miss even when you look close. Line up on the same lane before you commit. Jumping can dodge a low swing, but a jump that lands in a crowd is worse than a short step backward.</p>

      <h2>Crowd control without panic</h2>
      <p>Street Punks are the light, common fighters. Frat Boys are a bit tougher and quicker. Bruisers are slower, heavier, and hit harder. Later maps mix more of the heavier types. Treat a mixed crowd as a sorting problem. Knock down the nearest threat, then turn toward whoever is winding up.</p>
      <p>Do not chase a runner across the whole map while two others close in behind you. Clear the pocket you are standing in. If the group stacks on one side, walk through them only when you have a dash or a throw ready. Double-tap left or right to run. A running punch or kick becomes a dash attack, which is useful for breaking a line, not for sightseeing.</p>
      <p>Throws are crowd control. Walk into a thug to grab him. From a grab, punch for knees or a headbutt, or kick to throw. A thrown body can knock down other gang members. That is often safer than trading punches with three people at once. Power Throw, once purchased, makes throws much more decisive, but the basic throw is already worth practicing on Downtown.</p>

      <h2>Movement habits that keep you alive</h2>
      <p>Walk more than you run. Running is for closing a gap or escaping a corner, not for every step. Keep your back away from the edge of the screen when you can, because a corner turns a small crowd into a wall. If you are trapped, grab the nearest fighter and throw him into the others, or jump out and re-center.</p>
      <p>Pick up what the street offers. Later maps leave tasers, pistols, and uzis on the ground. Bosses drop nunchucks, a knife, dynamite, bombs, a pistol, or a shotgun. A weapon changes your range, but it also makes you a target. If a gang member grabs a gun, deal with that person first. When you knock an armed thug down, the weapon drops and can be taken.</p>
      <p>Once each map visit, a gang member midway through the fight can drop a glowing energy drink that restores a large chunk of health. Take it when you are hurt. Leaving it on the ground while you chase coins is a poor trade.</p>

      <h2>Shops, coins, and when to spend</h2>
      <p>Some maps have Mo’s Shop. Coins also feed a purse on the main menu. You can buy punch, kick, jump, aim, throw, and speed a level at a time, and you can buy extra fighters such as Nina Knox, Lila Spark, Moose, and Duke Vendo. Early on, a health refill or a modest combat upgrade is more useful than saving for a luxury unlock while you are still learning Downtown and Riverside Park.</p>
      <p>Saved progress remembers the map you reached, coins, purchased upgrades, the fighter you picked, unlocks, and mute. That save lives in the browser or app storage on that device. Clearing site data removes it. The beginner’s job is to reach the next map with a fighter you understand, not to buy every upgrade before Back Alley.</p>

      <h2>Bosses and the later city</h2>
      <p>Each of the seven maps ends with a boss: Nunchuck Nick, Switchblade Sal, Dynamite Dan, Boom Boom Bruno, Pistol Pete, Buckshot Bubba, and The Titan. Bosses have more health and a signature weapon or style. Clear the extra gang that appears before the boss, then fight the boss in open space. Stay off the weapon’s favorite lane. When the boss drops the weapon, decide quickly whether picking it up is worth the pause.</p>
      <p>The Titan is the last street boss and a different scale of fight. Arrive with a plan: keep moving, punish the recovery after a heavy swing, and do not stand still to trade hits. After the Titan, later unlocks and extra modes open up, including Hard and New Game+ for players who want the same city with more pressure. Those modes assume you already know spacing. They are a poor place to learn it.</p>

      <h2>A simple first-run plan</h2>
      <ol>
        <li>Pick Ricky or another free starter and clear Downtown without rushing the shop.</li>
        <li>Practice one grab and one throw on every map until the motion is automatic.</li>
        <li>Line up on the same lane before every punch.</li>
        <li>Interrupt or dodge when you see a wind-up or a red warning flash.</li>
        <li>Spend coins on survival first: health, then a combat upgrade you will actually feel.</li>
        <li>Treat each boss as a spacing test, not a button mash.</li>
      </ol>
      <p>When the street feels readable, try <a href="/street-brawler/wrestling/">Ring Brawl</a> or read the <a href="/guides/ring-brawl-modes.html">Ring Brawl mode guide</a>. The punches are familiar. The room is smaller, so mistakes show up faster.</p>
""",
)

article(
    "guides",
    "Ring Brawl Mode Guide",
    "How Ring Brawl Survival and Normal modes work, including the cycling gang card, the ten-fight Titan Crown ladder, and ring positioning.",
    "guides/ring-brawl-modes.html",
    [("/guides.html", "Guides"), (None, "Ring Brawl Mode Guide")],
    "Ring Brawl Mode Guide",
    "Guide · Ring Brawl",
    """
      <p class="lede">Ring Brawl is Street Brawler’s combat moved into one raised wrestling ring. The title screen offers two modes: Survival and Normal. They share punches, kicks, jumps, grabs, and rage, but they ask for different kinds of patience. Play at <a href="/street-brawler/wrestling/">mattk311.github.io/street-brawler/wrestling/</a>.</p>

      <h2>The ring is a smaller street</h2>
      <p>You still move on a 2D plane with depth. The difference is the walls of the contest: there is less room to wander, and every opponent starts across from you. Chairs and bats sit near the corners. They are tools, not decorations. A chair or bat has limited uses and can break. If an opponent picks one up, treat that fighter as armed until the weapon drops.</p>
      <p>Because the space is tight, lane alignment matters even more than it does on a city map. If you punch on the wrong depth, you whiff and eat the counter. Step to the opponent’s lane, strike, then change lane if a weapon swing is coming. Jumping is useful, but landing beside a Bruiser is not a plan.</p>

      <h2>Survival: cycle until you fall</h2>
      <p>Survival is the endless card. Opponents cycle through Street Punk, Frat Boy, and Bruiser, in that order, and the cycle repeats. Match 1 is a Street Punk. Match 2 is a Frat Boy. Match 3 is a Bruiser. Match 4 is a Street Punk again. The run continues until you are defeated. There is no final boss waiting at a fixed number. The score is how far you lasted.</p>
      <p>Each Survival opponent is a one-on-one knockout. After a win, the next fighter enters. Your health is restored between matches, so the mode is about consistency rather than carrying damage across a whole card. That sounds generous until a later Bruiser catches you in a corner. The pattern is readable, which is the point: you can learn what each type wants.</p>
      <ul>
        <li><strong>Street Punk:</strong> lighter and less damaging. Use him to reset your spacing and rebuild the rage meter without taking wild risks.</li>
        <li><strong>Frat Boy:</strong> quicker. Do not assume the Punk timing still works. Wait for the step-in, then punish.</li>
        <li><strong>Bruiser:</strong> slower and heavier. Give him room, avoid trading, and use a grab or a corner weapon when the opening is real.</li>
      </ul>
      <p>Survival rewards a calm loop. Win the current match cleanly. Do not spend the whole fight in the opponent’s face. If you are ahead, keep the same spacing that got you ahead. Most Survival losses come from impatience after a few easy wins, not from a hidden rule change.</p>

      <h2>Normal: ten fights for the Titan Crown</h2>
      <p>Normal is a structured ladder of ten one-on-one fights. The card is fixed:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Fight</th><th>Opponent</th><th>Notes</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>Street Punk</td><td>Opening match. Learn the ring.</td></tr>
            <tr><td>2</td><td>Frat Boy</td><td>Faster gang fighter.</td></tr>
            <tr><td>3</td><td>Bruiser</td><td>Title match for the Alley Belt.</td></tr>
            <tr><td>4</td><td>Nunchuck Nick</td><td>First boss. Watch the weapon.</td></tr>
            <tr><td>5</td><td>Switchblade Sal</td><td>Close-range blade pressure.</td></tr>
            <tr><td>6</td><td>Dynamite Dan</td><td>Title match for the Rumble Belt.</td></tr>
            <tr><td>7</td><td>Boom Boom Bruno</td><td>Explosive boss. Do not stand in the blast lane.</td></tr>
            <tr><td>8</td><td>Pistol Pete</td><td>Title match for the Main Event Belt. Respect the aim line.</td></tr>
            <tr><td>9</td><td>Buckshot Bubba</td><td>Shotgun boss. Stay out of the close cone.</td></tr>
            <tr><td>10</td><td>The Titan</td><td>Title match for the Titan Crown.</td></tr>
          </tbody>
        </table>
      </div>
      <p>Fights 3, 6, 8, and 10 are title matches. Winning them awards the Alley Belt, Rumble Belt, Main Event Belt, and Titan Crown. The HUD marks a title match so you know the stakes before the bell. Progress on the Normal card is saved on the device, including the fight number and the belt you hold.</p>

      <h2>What a Normal loss costs</h2>
      <p>A loss in Normal is not a full reset to fight 1. The game drops you back three fights, and you lose the belt you were holding. If you fall on fight 8, you resume around fight 5, without the Main Event Belt. That setback is the mode’s tension. You can recover, but you cannot shrug off a careless title match.</p>
      <p>Because of that rule, play Normal like a tournament, not like Survival. On a title fight, take fewer risks. Use the corner props if they help, but do not chase a chair across the ring while a boss winds up. If your health is low, stop looking for a stylish finish and start looking for a safe knockdown.</p>

      <h2>Reading patterns and using the ring</h2>
      <p>Gang opponents still telegraph. Watch the pause before a swing. Bosses have more health and a signature threat: nunchucks, a knife, dynamite, bombs, a pistol, a shotgun, or the Titan’s size and armor. Armed bosses can be disarmed. When the weapon is gone, the fight changes, and that is often your best window.</p>
      <p>Ring positioning is about corners and center. The center gives you room to step either way. A corner gives the opponent a wall to pin you against. If you are pushed toward a corner, grab or throw to reverse the position rather than punching in place. Props near the corners are worth a short trip only when the opponent is down or far enough away that the pickup is safe.</p>
      <p>Rage is a finisher, not an opener. Fill the meter with ordinary hits, then spend it when the opponent is committed or when a boss is in recovery. Using rage on a full-health Bruiser at the start of a match wastes the one burst that could have closed a dangerous fight later.</p>

      <h2>Which mode to play first</h2>
      <p>Play Survival first if you want repetition. The three gang types teach the ring without a ten-fight memory. Play Normal when you want a goal with a name on it. The Titan Crown is the end of that card, and the path there is the seven bosses you may already know from Street Brawler, now fought one at a time with nowhere to walk away.</p>
      <p>If the punches themselves still feel new, start with the <a href="/guides/street-brawler-beginners.html">Street Brawler beginner’s guide</a>. The same spacing rules apply here. The ring simply gives you fewer places to hide a mistake.</p>
""",
)

article(
    "guides",
    "Classic NES Brawler Design & Mechanics Breakdown",
    "What made classic 8-bit and 16-bit beat-’em-ups such as River City Ransom readable, and how those design lessons apply to modern browser arcade games.",
    "guides/nes-brawler-design.html",
    [("/guides.html", "Guides"), (None, "Classic NES Brawler Design")],
    "Classic NES Brawler Design &amp; Mechanics Breakdown",
    "Guide · Design",
    """
      <p class="lede">River City Ransom and the other classic console beat-’em-ups were not popular because they had long tutorials. They were popular because a player could look at the screen, understand the danger, and try one more block. This article looks at those design habits and at how they translate to a browser or phone game in 2026.</p>
      <p>Street Brawler is inspired by that NES lineage, especially the street-and-shop structure people remember from River City Ransom. It is an original game, not a port. The useful question is which old constraints still make a fight readable when the hardware is a laptop or a phone.</p>

      <h2>A small verb set beats a long combo list</h2>
      <p>Classic brawlers gave you walk, jump, punch, kick, and sometimes grab. Mastery came from timing those few verbs against a crowd, not from memorizing a twenty-input string. That constraint is even more important on the web. A first-time visitor may give the game thirty seconds. If the first fight requires a manual, the tab closes.</p>
      <p>Street Brawler keeps punch, kick, jump, grab, throw, and rage. Ring Brawl keeps the same verbs. Depth comes from enemy types, weapons, and positioning. A new player can clear Downtown with punch and kick. A returning player can start throwing bodies into bodies. The ceiling is there, but the floor is reachable.</p>

      <h2>Readable enemies and readable space</h2>
      <p>On an NES screen, sprites were small, so designers used silhouette, color, and wind-up frames to tell you who was dangerous. A slow heavy fighter and a fast light fighter had to look different at a glance. The same rule applies on a modern display. Street Punk, Frat Boy, and Bruiser are not just palette swaps with hidden numbers. They move and hit differently, and the later maps lean harder on the heavier types.</p>
      <p>Belt-scrolling space is another old lesson. You move left and right, but you also move up and down the street. That second axis is what makes a crowd interesting. If everyone stood on one line, the game would be a timing test. With depth, lining up a punch is a skill. Browser games sometimes flatten this because touch controls are hard. These games keep the lane because the lane is the genre.</p>

      <h2>Shops, money, and a reason to walk forward</h2>
      <p>River City Ransom made the neighborhood feel like a place because you could earn money, buy food or books, and come back stronger. The shop was not a separate menu disconnected from the fight. It sat on the map. Street Brawler uses the same idea with coins, Mo’s Shop, and a purse that can buy training and extra fighters. The shop gives a short pause between scraps and a reason to pick up what fallen gang members drop.</p>
      <p>The modern caution is to keep the economy honest. A browser game should not pretend to be a live service with invented player economies. Coins here are local game state. They buy in-game upgrades. They are not a claim about a marketplace or a player count.</p>

      <h2>Bosses as exams, not cutscenes</h2>
      <p>Classic bosses worked when they tested the skill the stage had been teaching. A weapon boss asked you to respect range. A heavy boss asked you to stop mashing. Street Brawler’s seven map bosses follow that pattern, ending with The Titan. Ring Brawl then reuses those bosses as a one-on-one card, which is a different exam: no crowd to throw, just the weapon and the ring.</p>
      <p>A boss should telegraph. If the player cannot see the dangerous moment, the loss feels like a coin flip. Armed thugs in these games flash a warning. Gun users show an aim line. Those cues are the modern equivalent of a long NES wind-up animation.</p>

      <h2>What changes on the web and on a phone</h2>
      <p>A cartridge game assumed a pad and a television. A browser game assumes a keyboard, a mouse, or two thumbs. The design has to survive all three. That means large touch targets, a layout that can sit in landscape, and a keyboard map that does not fight the browser’s own shortcuts more than necessary. It also means the game loop must stay stable when the tab is resized.</p>
      <p>Save design changes too. A console save lived on a cart or a memory card. A browser save lives in local storage on that device. The player should be able to close the tab and continue. The publisher should not pretend that save is an online account. These games keep progress on the device and say so.</p>
      <p>Audio and ads also need restraint. Classic arcade games were loud because the cabinet was loud. A browser tab shares a desk with other work. Mute exists. Ads, when shown, belong between maps or as optional rewarded offers, not on top of a thin page with nothing to play or read. That last point is also why this hub exists as a content site rather than a single sentence and a link.</p>

      <h2>Lessons that still hold</h2>
      <ol>
        <li>Teach the verbs in the first fight, not in a wall of text.</li>
        <li>Make enemy types readable by motion and silhouette.</li>
        <li>Keep depth movement, because it is the genre’s second skill.</li>
        <li>Put shops and rewards on the path, not in a disconnected store.</li>
        <li>Let bosses test a skill the player has already practiced.</li>
        <li>Respect the device: keyboard, touch, local saves, and a way to mute.</li>
      </ol>
      <p>If you want the practical version of those lessons, play <a href="/street-brawler/">Street Brawler</a> and notice how Downtown teaches the street before the later maps add weapons. Then read the <a href="/guides/desktop-android-play.html">desktop and Android play guide</a> for the device side of the same design.</p>
""",
)

article(
    "guides",
    "Playing Browser Arcade Games on Desktop & Android",
    "How to play Street Brawler and Ring Brawl with a keyboard or touch controls, plus fullscreen, PWA install, and local save tips.",
    "guides/desktop-android-play.html",
    [("/guides.html", "Guides"), (None, "Desktop & Android Play")],
    "Playing Browser Arcade Games on Desktop &amp; Android",
    "Guide · Devices",
    """
      <p class="lede">Street Brawler and Ring Brawl are browser games first. You open a URL and play. The same pages also work on Android, either in the browser or through the Street Brawler Android app. This guide covers the practical differences so the device does not get in the way of the fight.</p>

      <h2>Where to open the games</h2>
      <p>Street Brawler is at <a href="/street-brawler/">https://mattk311.github.io/street-brawler/</a>. Ring Brawl is at <a href="/street-brawler/wrestling/">https://mattk311.github.io/street-brawler/wrestling/</a>. Both are installable progressive web apps. After the first successful load, a service worker can cache the game files so you can keep playing offline. Advertising scripts are not cached; they always come from the network when ads are requested.</p>
      <p>This hub, the pages you are reading now, is a separate set of articles on the same domain. The Play links leave the hub and open the games.</p>

      <h2>Desktop keyboard play</h2>
      <p>Use a current desktop browser. Click the game once so it can start audio. Then:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Action</th><th>Keys</th></tr></thead>
          <tbody>
            <tr><td>Move</td><td>Arrow keys or WASD</td></tr>
            <tr><td>Punch</td><td>Z, J, or Enter</td></tr>
            <tr><td>Kick</td><td>X or K</td></tr>
            <tr><td>Jump</td><td>C, L, or Space</td></tr>
            <tr><td>Rage</td><td>V or B</td></tr>
            <tr><td>Mute</td><td>M</td></tr>
          </tbody>
        </table>
      </div>
      <p>Double-tap left or right to run. Walk into an enemy to grab. The games call preventDefault on the mapped keys so arrows and Space do not scroll the page while you fight. If a key seems dead, click the canvas again. Browser focus is easy to lose when you alt-tab.</p>
      <p>A laptop trackpad is a poor substitute for the movement keys. Use the keyboard for play and the pointer only for menus. Fullscreen, using the browser’s fullscreen control, gives the canvas more room and hides distracting tabs. Landscape is the intended shape. A narrow portrait window still works, but the street becomes shorter.</p>

      <h2>Android and other touch screens</h2>
      <p>On a touch device the games show an analog-style D-pad and four action buttons: Jump, Rage, Punch, and Kick. The D-pad reads the angle of your thumb, with a small dead zone in the center. Once a finger owns the pad, it keeps control even if the thumb drifts. That is deliberate. Thumbs slide during a fight.</p>
      <p>Hold the phone in landscape. The layout reserves space for the pad and buttons so they do not cover the fighters. If the controls are missing, reload the page. Touch UI appears when the browser reports touch support. You can also add <code>?touch</code> to the game URL if you need to force the on-screen controls on a hybrid device.</p>
      <p>Use the device’s own fullscreen or “Add to Home screen” option to install the PWA. An installed game opens without the browser chrome and feels closer to an arcade cabinet. The Android app for Street Brawler opens the same web game. Digital Asset Links for that app are published on this domain at <a href="/.well-known/assetlinks.json">/.well-known/assetlinks.json</a>.</p>

      <h2>Saves, mute, and switching devices</h2>
      <p>Progress is stored in local browser or app storage. Street Brawler and Ring Brawl keep separate save keys, so clearing one game’s data does not have to wipe the other, but clearing all site data for this domain will remove both. Mute is remembered. Leaderboards for Survival stay on the device. There is no publisher account to sync a purse from a laptop to a phone.</p>
      <p>If you play on two devices, treat them as two cabinets. That is a limitation, and it is also why the games can work offline after the first visit. Nothing about your run has to leave the device for the fight to continue.</p>

      <h2>Performance and common snags</h2>
      <ul>
        <li>Close other heavy tabs if the canvas stutters. The games draw with Canvas 2D and pixel scaling.</li>
        <li>If audio is silent, click or tap once, then check mute. Browsers often block sound until a gesture.</li>
        <li>If an old version seems stuck, reload. The service worker updates when a new cache name ships.</li>
        <li>If ads fail to load, the game continues. An ad blocker or an offline session should not trap you on a blank screen.</li>
        <li>Private browsing may discard local saves when the window closes. Use a normal window if you want progress to last.</li>
      </ul>
      <p>When the controls feel natural, the <a href="/guides/street-brawler-beginners.html">beginner’s guide</a> is the next useful page. Device comfort first, then spacing.</p>
""",
)

article(
    "devlog",
    "Bringing Retro Beat-’Em-Ups to the Browser & Android",
    "Developer notes on the HTML5 Canvas loop, responsive layout, service workers, Digital Asset Links, and the Android packaging of Street Brawler.",
    "devlog/browser-android.html",
    [("/devlog.html", "Devlog"), (None, "Browser & Android")],
    "Bringing Retro Beat-’Em-Ups to the Browser &amp; Android",
    "Devlog · Engineering",
    """
      <p class="lede">Street Brawler started as a question with a practical answer: can a River City Ransom-inspired brawler live at a URL, stay readable on a phone, and still ship as an Android app without becoming two different games? The current answer is one Canvas game, hosted on this domain, opened by browsers and by the Android package.</p>

      <h2>The Canvas loop</h2>
      <p>The game is a single HTML page with a 2D canvas. Sprites, backgrounds, and the HUD are drawn in code. The simulation runs in game units. Rendering maps those units onto pixels so the same fight can scale to a laptop window or a phone screen. The main loop uses <code>requestAnimationFrame</code>. Each frame advances a time accumulator, steps the simulation, then draws. That split keeps movement from racing ahead on a fast display and from stuttering as badly when a frame is late.</p>
      <p>Pixel art wants nearest-neighbor scaling. The canvas uses crisp image rendering so a punch does not turn into a blur when the window grows. Backgrounds are built per map theme, with a shop front on the maps that have Mo’s Shop. The HUD has to stay large enough to read on a phone, which is why later versions enlarged the HUD and the shop rather than leaving desktop-sized type on a small screen.</p>

      <h2>Responsive layout and two input languages</h2>
      <p>Desktop play is a keyboard map: arrows or WASD, plus punch, kick, jump, and rage. Touch play is a different layout, not a stretched keyboard. The D-pad is analog-style: direction comes from the touch angle, in eight sectors, with a dead zone. Action buttons sit on the other side. Portrait and landscape both have to work, but landscape is the intended cabinet. The layout code measures the viewport, decides whether touch controls are showing, and places the canvas so the pad does not cover the fight.</p>
      <p>This is the unglamorous part of a browser brawler. If the canvas is the wrong size, spacing becomes unfair. If the D-pad loses a finger mid-combo, the player blames the game, not the event handler. Touch identifiers are tracked so a thumb on the pad and a thumb on Punch can exist at the same time.</p>

      <h2>Offline cache without caching ads</h2>
      <p>Each game registers a service worker. The worker caches the game shell so a return visit can start without a network. It deliberately does not cache Google advertising scripts. Those requests must reach the network. If an ad cannot load, the game continues. That rule matters for a title that may show interstitial ads between maps in the browser.</p>
      <p>Street Brawler and Ring Brawl use separate caches. A Ring Brawl update should not pretend to be a Street Brawler update. Cache names change when a version ships so old files can be dropped.</p>

      <h2>Digital Asset Links and the Android package</h2>
      <p>The Android package name is <code>io.github.mattk311.streetbrawler</code>. This user site publishes Digital Asset Links at <a href="/.well-known/assetlinks.json">/.well-known/assetlinks.json</a>. That file tells Android that the app is allowed to handle URLs on this domain. The file is small, and it has to stay reachable. A pretty homepage is useless to the app if that JSON disappears.</p>
      <p>An earlier Android approach used a Trusted Web Activity, which opens the site in Chrome. The current Android project is a WebView registered with the Google Mobile Ads SDK. The reason is advertising, not nostalgia. AdMob’s web-game setup expects a WebView the Mobile Ads SDK can see. A Trusted Web Activity runs in Chrome, so that SDK cannot serve the in-app ads. The game still asks for ads through the same Ad Placement API calls. In a browser those calls stay on AdSense. Inside the app they can be served by AdMob when the ad unit IDs are set.</p>
      <p><code>app-ads.txt</code> on this domain is the AdMob counterpart to <code>ads.txt</code>. Both files authorize the same publisher ID. They are part of the site even though they are not articles.</p>

      <h2>What “no install” still requires</h2>
      <p>A URL is a kind of install. The first visit downloads the page, the worker caches it, and the player can come back. The publisher still owes a privacy policy, a way to contact someone, and pages that explain the games. The games can be the product. The hub has to be the publisher content around that product. That is the work this site is doing now.</p>
      <p>The next engineering note is about mode design: <a href="/devlog/ring-brawl-modes.html">Survival and Normal in Ring Brawl</a>.</p>
""",
)

article(
    "devlog",
    "Designing Survival and Normal Modes for Ring Brawl",
    "How Ring Brawl balances an endless Survival card against a structured ten-fight Normal tournament for the Titan Crown.",
    "devlog/ring-brawl-modes.html",
    [("/devlog.html", "Devlog"), (None, "Ring Brawl Modes")],
    "Designing Survival and Normal Modes for Ring Brawl",
    "Devlog · Design",
    """
      <p class="lede">Ring Brawl could have been a single endless fight. It is not. The title screen offers Survival and Normal because those two loops answer different moods. One asks how long you can last. The other asks whether you can finish a card and keep a crown.</p>

      <h2>Why the ring needed modes at all</h2>
      <p>Street Brawler already has a long campaign: seven maps, shops, bosses, and later extras such as Survival waves on the street. Ring Brawl removes the walk between turfs. Without a second structure, the ring would either end too quickly or repeat without a goal. Modes give the same combat two clocks.</p>
      <p>The shared rules stay shared. Both modes are one-on-one. Both restore the setup between matches. Both use the same fighters, props, and controls. The difference is the card and the cost of losing.</p>

      <h2>Survival as a readable cycle</h2>
      <p>Survival cycles Street Punk, Frat Boy, and Bruiser. The order is fixed: punk, frat, bruiser, then repeat. Health is restored between matches. The run ends on defeat. That design is easy to explain and hard to exhaust, because the player is always one match away from a type they already know.</p>
      <p>The cycle also teaches. A Street Punk is a chance to reset. A Frat Boy asks for quicker reactions. A Bruiser asks for patience. If Survival mixed random bosses into that loop, the mode would become a lottery. The current card keeps the lesson stable and lets the player’s own mistakes end the run.</p>
      <p>On-device boards remember a best Survival result. That is a local high score, not a global ranking. The share button can send a screenshot and a short result line. Those features support the “one more match” loop without inventing an online league.</p>

      <h2>Normal as a ten-fight tournament</h2>
      <p>Normal is ten fights. The first three are the same gang types, with rising health and pressure. Fights four through ten are the Street Brawler bosses, ending with The Titan. Title matches sit on fights 3, 6, 8, and 10, awarding the Alley Belt, Rumble Belt, Main Event Belt, and Titan Crown.</p>
      <p>The belts are pacing tools. A ten-fight card can feel like a chore if nothing changes until the last match. A title every few fights gives the player a smaller crown to defend. The HUD labels those matches so the stakes are visible before the first punch.</p>
      <p>A Normal loss drops the player back three fights and removes the held belt. That is harsher than Survival’s simple game over, and it should be. Survival already ended. Normal is a tournament in progress. The setback says: you were close enough that the card remembers you, and careless enough that the belt does not.</p>

      <h2>Balance between endless and structured</h2>
      <p>Survival can go long, so it must not demand perfect health management across matches. Restoring health between knockouts keeps the mode about the current opponent. Normal can afford more memory, because the card is short and saved. The device stores the fight number and title rank so a player can leave and return to the tournament.</p>
      <p>Boss tuning in Normal is closer to a duel than to a street brawl. There is no crowd to throw into a boss. Props in the corners become more important. Armed bosses can still be disarmed. Those details keep the later fights from becoming pure health sponges.</p>
      <p>The design test is simple. A player who wants a short session can open Survival and stop whenever the run ends. A player who wants a named goal can open Normal and chase the Titan Crown. Neither mode should require the other. Both should still feel like Ring Brawl.</p>
      <p>The player-facing version of these rules is the <a href="/guides/ring-brawl-modes.html">Ring Brawl mode guide</a>.</p>
""",
)

article(
    "devlog",
    "Adding Automated Tests & CI to Browser Games",
    "Why Street Brawler and Ring Brawl use automated game-logic tests, and how GitHub Actions runs those suites on every push.",
    "devlog/automated-tests.html",
    [("/devlog.html", "Devlog"), (None, "Automated Tests & CI")],
    "Adding Automated Tests &amp; CI to Browser Games",
    "Devlog · Testing",
    """
      <p class="lede">A browser game can look fine and still be broken. A grab can stop connecting. A title match can forget to award a belt. A save can load the wrong map. Those bugs are easy to miss in a five-minute play session and expensive to rediscover after a graphics change. Street Brawler and Ring Brawl now have automated tests that run in CI for that reason.</p>

      <h2>What the suites actually cover</h2>
      <p>The game repository is <a href="https://github.com/mattk311/street-brawler">github.com/mattk311/street-brawler</a>. The test runner is <code>npm test</code>, which executes Node suites against Chrome through Puppeteer. The suites are split by job:</p>
      <ul>
        <li><code>test/assets.mjs</code> checks that expected game assets and pages are present.</li>
        <li><code>test/street-brawler.mjs</code> drives Street Brawler logic and page behavior.</li>
        <li><code>test/ring-brawl.mjs</code> covers Ring Brawl, including the ring card and mode flow.</li>
        <li><code>test/comet-finale.mjs</code> covers the later Cal Comet path and finale cases that are easy to break while editing the campaign.</li>
      </ul>
      <p>These are not screenshot beauty contests. They boot the game, call into a debug surface the tests are allowed to use, and assert that rules still hold. A visual refresh can change a sprite and still pass if the grab, the save, and the title match still work. A rules change that forgets Ring Brawl’s Normal card should fail even if the title screen still draws.</p>

      <h2>Why two games need shared discipline</h2>
      <p>Ring Brawl grew out of Street Brawler. They share combat ideas, fighters, and a lot of presentation. That sharing is useful and dangerous. A change to grab reach or weapon drops can fix one game and quietly alter the other. Separate suites force both titles to prove themselves after a shared edit.</p>
      <p>The games also have debug query flags used by tests, such as jumping to a map or unlocking a fighter for a session. Those flags are written so a test session does not rewrite the player’s saved progress. That detail matters. A test that “helps” by writing local storage would be a bug of its own.</p>

      <h2>CI on every push</h2>
      <p>GitHub Actions runs the suite on push, pull request, and manual dispatch. The workflow checks out the repository, installs Node 22, runs <code>npm ci</code>, finds Chrome on the runner, and executes the full test command. The job has a time limit. If Chrome is missing, the run fails instead of skipping the browser tests. That is the correct failure. A green check that never opened the game would be theater.</p>
      <p>There is also an Android debug build workflow. Packaging can break even when the Canvas game still runs in Chrome. CI is not a substitute for playing the game, but it is a net under the boring regressions: missing files, broken mode transitions, and finale states that only appear after a long unlock path.</p>

      <h2>What tests do not replace</h2>
      <p>Automated tests do not tell you whether a punch feels good. They do not tell you whether a phone D-pad is comfortable. They do not write the privacy policy. They do catch the class of mistakes that appear when a one-file Canvas game grows: a renamed save key, a boss that no longer drops a weapon, a Normal loss that resets the wrong fight.</p>
      <p>For a solo browser game, that net is the difference between shipping a tweak and spending the evening rediscovering a bug you already fixed last month. The hub can describe the games. The repository still has to prove they boot.</p>
      <p>Related reading: <a href="/devlog/browser-android.html">the browser and Android engineering notes</a>.</p>
""",
)

write(
    "about.html",
    chrome(
        "about",
        "About Matt Kennedy & Techgration LLC",
        "About Matt Kennedy, Techgration LLC, and the Street Brawler and Ring Brawl browser arcade games.",
        f"{SITE}/about.html",
        """
  <div class="wrap">
    <article class="prose">
      <p class="kicker">About</p>
      <h1>Matt Kennedy, Techgration LLC, and two browser brawlers</h1>
      <p class="lede">I am Matt Kennedy, an Arizona-based software engineer and retro arcade game developer. Techgration LLC is the company behind this work. This site is the public home for Street Brawler and Ring Brawl.</p>

      <h2>Why these games exist</h2>
      <p>I grew up on the clarity of classic console games. A beat-’em-up such as River City Ransom did not need a long setup. You walked onto a street, learned a few buttons, and understood the fight. Street Brawler is my original take on that feeling: a 16-bit-style city, shops, gangs, and bosses, built to run in a browser tab.</p>
      <p>Ring Brawl came from the same combat and a smaller stage. Some sessions want a campaign. Some sessions want one more match. The ring game keeps Survival as an endless cycle of Street Punk, Frat Boy, and Bruiser, and Normal as a ten-fight ladder for the Titan Crown.</p>

      <h2>Fast, accessible, no-install play</h2>
      <p>The design goal is a game you can open without a store install. A desktop browser and a keyboard are enough. A phone browser and two thumbs are enough. The games can also be installed as progressive web apps, and Street Brawler has an Android package that opens the same web game. Progress stays on the device. There is no publisher account.</p>
      <p>I care about the unglamorous parts of that promise: a readable layout, touch controls that survive a sliding thumb, a mute button, local saves, and a privacy policy that says what ads and storage actually do. The games may show Google ads. The articles on this hub exist so the site is more than a launch button.</p>

      <h2>How the work is published</h2>
      <p>The playable games are hosted at <a href="/street-brawler/">/street-brawler/</a> and <a href="/street-brawler/wrestling/">/street-brawler/wrestling/</a>. The source, automated tests, and Android project are public at <a href="https://github.com/mattk311/street-brawler">github.com/mattk311/street-brawler</a>. This repository, <a href="https://github.com/mattk311/mattk311.github.io">mattk311.github.io</a>, serves the hub, <a href="/ads.txt">ads.txt</a>, <a href="/app-ads.txt">app-ads.txt</a>, and the Android Digital Asset Links file.</p>
      <p>If you want to talk about a bug, a control problem, or a page on this site, use the <a href="/contact.html">contact page</a>. The address is <a href="mailto:matt.kennedy.dev@gmail.com">matt.kennedy.dev@gmail.com</a>.</p>

      <h2>What I will not claim</h2>
      <p>This site does not invent download totals, player counts, or quoted reviews. The games are small, original projects. The honest pitch is that they are free to open, they play with a keyboard or a touch pad, and the source is public. If a guide describes a rule, that rule is in the current game: seven Street Brawler maps, Ring Brawl Survival’s cycling gang card, and the ten-fight Normal ladder that ends with the Titan Crown.</p>
      <p>Arizona is the publisher’s location. There is no public storefront and no walk-in office. Email and the GitHub repository are the supported ways to reach the work.</p>
    </article>
  </div>
""",
    ),
)

write(
    "privacy.html",
    chrome(
        "privacy",
        "Privacy Policy — Street Brawler Hub",
        "Privacy policy for mattk311.github.io covering Google AdSense, advertising cookies, local game storage, and publisher contact.",
        f"{SITE}/privacy.html",
        """
  <div class="wrap">
    <article class="prose">
      <p class="kicker">Privacy</p>
      <h1>Privacy Policy</h1>
      <p class="meta">Last updated December 25, 2026. Publisher: Matt Kennedy / Techgration LLC.</p>
      <p>This policy describes how the website <a href="https://mattk311.github.io/">https://mattk311.github.io/</a> handles information. It covers this hub and the games hosted on the same domain, Street Brawler and Ring Brawl. A shorter game-specific notice also remains at <a href="/street-brawler/privacy.html">/street-brawler/privacy.html</a>.</p>

      <h2>Who we are</h2>
      <p>The publisher is Matt Kennedy / Techgration LLC, an Arizona-based software developer. Contact: <a href="mailto:matt.kennedy.dev@gmail.com">matt.kennedy.dev@gmail.com</a>. We do not publish a personal phone number or home address.</p>

      <h2>What this site is</h2>
      <p>The hub pages are informational articles, guides, and contact information. The games are single-player browser titles. We do not offer user accounts, comments, or a newsletter signup. We do not run our own analytics product on this hub.</p>

      <h2>Information we collect</h2>
      <p>We do not ask you to create an account, and we do not collect your name, phone number, or postal address through the games or this hub. If you email us, we receive the address and message you send, and we use that only to reply and to keep a record of the correspondence.</p>
      <p>Like most websites, the hosting provider may process standard technical logs such as IP address, browser type, and requested URL in order to deliver the pages. This site is hosted on GitHub Pages. GitHub’s handling of that data is described in GitHub’s own privacy documentation.</p>

      <h2>Google AdSense and advertising cookies</h2>
      <p>This site and the games may show Google ads. The publisher ID is <code>ca-pub-2660467078967874</code>. Third-party vendors, including Google, use cookies to serve ads based on a user’s prior visits to this website or other websites. Google’s use of advertising cookies enables it and its partners to serve ads based on visits to this site and/or other sites on the Internet.</p>
      <p>Google may use the DoubleClick cookie and similar advertising technologies to personalize and measure ads. In a web browser, game ads are requested through Google AdSense / the AdSense Ad Placement API. Inside the Street Brawler Android app, the same game ad requests may be served by Google AdMob.</p>
      <p>You may opt out of personalized advertising by visiting Google Ads Settings at <a href="https://adssettings.google.com/">https://adssettings.google.com/</a>. You may also opt out of some third-party vendors’ use of cookies for personalized advertising by visiting <a href="https://optout.aboutads.info/">https://optout.aboutads.info/</a>.</p>
      <p>Google’s use of information from sites or apps that use its services is described at <a href="https://policies.google.com/technologies/partner-sites">https://policies.google.com/technologies/partner-sites</a>. Google’s advertising policies are at <a href="https://policies.google.com/technologies/ads">https://policies.google.com/technologies/ads</a>. Google’s privacy policy is at <a href="https://policies.google.com/privacy">https://policies.google.com/privacy</a>.</p>
      <p>If an ad cannot be shown — for example because a script is blocked, you are offline, or the request fails — the games continue without it. Hub articles remain readable without ads.</p>

      <h2>Local browser storage for game state</h2>
      <p>Street Brawler and Ring Brawl save progress on your device using local storage. That can include map or fight progress, coins, purchased upgrades, the selected fighter, unlocks, mute, Survival bests, badges, and similar game state. This data is not uploaded to us. Clearing site data for this domain, or uninstalling the Android app, removes it. Private browsing may discard it when the session ends.</p>
      <p>The games may register a service worker to cache game files for offline play. Advertising scripts are not stored in that cache.</p>

      <h2>Android app</h2>
      <p>The Street Brawler Android app opens the web game and includes the Google Mobile Ads SDK. That SDK may collect the Android advertising ID, device and app information, and ad interaction data to serve, measure, and personalize ads. Where required, the app asks for consent using Google’s consent message. Digital Asset Links for the app are published at <a href="/.well-known/assetlinks.json">/.well-known/assetlinks.json</a>.</p>

      <h2>Children</h2>
      <p>The games are cartoon brawlers with no blood or gore. This site is not directed at children under 13. We do not knowingly collect personal information from children.</p>

      <h2>Your choices</h2>
      <ul>
        <li>Use Google Ads Settings or AboutAds to limit personalized ads.</li>
        <li>Block or delete cookies in your browser.</li>
        <li>Clear local storage for this domain to erase game saves.</li>
        <li>Email <a href="mailto:matt.kennedy.dev@gmail.com">matt.kennedy.dev@gmail.com</a> with a privacy question.</li>
      </ul>

      <h2>Changes</h2>
      <p>If this policy changes, the updated date at the top of the page will change. Continued use of the site after an update means you have read the revised policy.</p>
    </article>
  </div>
""",
    ),
)

write(
    "contact.html",
    chrome(
        "contact",
        "Contact — Street Brawler Hub",
        "Contact Matt Kennedy about Street Brawler, Ring Brawl, bug reports, and this website.",
        f"{SITE}/contact.html",
        """
  <div class="wrap">
    <article class="prose">
      <p class="kicker">Contact</p>
      <h1>Contact the publisher</h1>
      <p class="lede">Questions about Street Brawler, Ring Brawl, this website, or the privacy policy can go to the publisher directly. There is no contact form and no phone line.</p>

      <h2>Email</h2>
      <p>Write to <a href="mailto:matt.kennedy.dev@gmail.com">matt.kennedy.dev@gmail.com</a>. Include the game name, whether you were on desktop or Android, and what you expected to happen. Screenshots help if a screen looks wrong.</p>

      <h2>Bug reports and source</h2>
      <p>The game source is public. You can also open an issue on GitHub for bugs and feedback: <a href="https://github.com/mattk311/street-brawler">https://github.com/mattk311/street-brawler</a>. Please do not post private personal information in a public issue.</p>

      <h2>Play links</h2>
      <ul>
        <li><a href="/street-brawler/">Play Street Brawler</a></li>
        <li><a href="/street-brawler/wrestling/">Play Ring Brawl</a></li>
        <li><a href="/privacy.html">Privacy Policy</a></li>
        <li><a href="/about.html">About the publisher</a></li>
      </ul>
      <p>Matt Kennedy / Techgration LLC is based in Arizona. This page does not list a street address or telephone number.</p>

      <h2>What to include in a bug report</h2>
      <p>A useful report names the game, the mode, and the device. For Street Brawler, say which map you were on and which fighter you picked. For Ring Brawl, say whether you were in Survival or Normal and which fight number was on screen. Mention whether you used a keyboard or the touch pad. If the problem is a save, say whether you were in a normal window or a private window, because private windows may drop local storage when they close.</p>
      <p>If the page itself failed to load, include the exact URL. Hub pages and game pages are different addresses. A missing article on this hub is a different problem from a fight that will not start at <code>/street-brawler/</code>.</p>

      <h2>What this inbox is for</h2>
      <p>Use email or GitHub for gameplay bugs, control problems, broken links on this hub, privacy questions, and corrections to a guide. I cannot restore a local save after site data has been cleared, because those saves never left your device. I also cannot look up an online account, because the games do not create one.</p>
      <p>Advertising questions that are about a specific Google ad should also be reviewed in Google’s own ads settings. Publisher questions about this site still belong in the email above.</p>
    </article>
  </div>
""",
    ),
)

write(
    "404.html",
    chrome(
        "missing",
        "Page not found — Street Brawler Hub",
        "The requested page is not on this site. Use the links to reach the games, guides, and publisher pages.",
        f"{SITE}/404.html",
        """
  <div class="wrap">
    <article class="prose">
      <p class="kicker">Missing page</p>
      <h1>That page is not on this site</h1>
      <p>The address may be mistyped, or the page may have moved. The games, guides, and publisher pages are still available from the links below.</p>
      <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/guides.html">Guides</a></li>
        <li><a href="/devlog.html">Devlog</a></li>
        <li><a href="/street-brawler/">Play Street Brawler</a></li>
        <li><a href="/street-brawler/wrestling/">Play Ring Brawl</a></li>
        <li><a href="/contact.html">Contact</a></li>
      </ul>
    </article>
  </div>
""",
        ads=False,
    ),
)

print("all pages written")

