#!/usr/bin/env python3
"""December 2026 printed-fact wave.

Files chapters 133-142 from the Wikipedia chapter list and Jump ToC,
opens a door for 143 after the official production skip, solicits volume 13
from the Jump comics calendar, and adds leftover rooms the archive never filed.

Printed facts only. No unpublished plot. No first-blade name.
No 118-120 solo rooms. No U+2014 em-dashes.
"""
from oct_lib import page, write_long, crumb_for, related, VIZ

# VIZ Sunday / Jump Monday sale / magazine issue
# Jump 2026 #45 = ch.133 is already on this desk.
CH = [
    dict(n=133, en="Misaka Version II", jp="巳坂二号", viz="4 October 2026",
         sale="5 October 2026", mag="Jump 2026 #45", issue="45", year="2026"),
    dict(n=134, en="Masters of the Sword", jp="剣豪", viz="11 October 2026",
         sale="12 October 2026", mag="Jump 2026 #46", issue="46", year="2026"),
    dict(n=135, en="The War Begins", jp="開戦", viz="18 October 2026",
         sale="19 October 2026", mag="Jump 2026 #47", issue="47", year="2026"),
    dict(n=136, en="Mikaboshi", jp="箕加星", viz="25 October 2026",
         sale="26 October 2026", mag="Jump 2026 #48", issue="48", year="2026"),
    dict(n=137, en="Fork", jp="分岐", viz="1 November 2026",
         sale="2 November 2026", mag="Jump 2026 #49", issue="49", year="2026"),
    dict(n=138, en="Heavy Charge", jp="重責", viz="8 November 2026",
         sale="9 November 2026", mag="Jump 2026 #50", issue="50", year="2026"),
    dict(n=139, en="Battle at Yagira Villa", jp="柳楽邸決戦", viz="15 November 2026",
         sale="16 November 2026", mag="Jump 2026 #51", issue="51", year="2026"),
    dict(n=140, en="Battle at Yagira Villa, Part 2", jp="柳楽邸決戦 弐", viz="22 November 2026",
         sale="23 November 2026", mag="Jump 2026 #52", issue="52", year="2026"),
    dict(n=141, en="Battle at Yagira Villa, Part 3", jp="柳楽邸決戦 参", viz="29 November 2026",
         sale="30 November 2026", mag="Jump 2026 #53", issue="53", year="2026"),
    dict(n=142, en="Battle at Yagira Villa, Part 4", jp="柳楽邸決戦 四", viz="6 December 2026",
         sale="7 December 2026", mag="Jump 2027 #1", issue="1", year="2027"),
]


def neighbor(n):
    prev_n = n - 1
    next_n = n + 1
    prev_c = next((c for c in CH if c["n"] == prev_n), None)
    next_c = next((c for c in CH if c["n"] == next_n), None)
    if prev_c:
        prev = (f"chapter-{prev_n}.html", f"Ch. {prev_n} {prev_c['en']}")
    else:
        prev = ("chapter-132.html", "Ch. 132 Misaka")
    if next_c:
        nxt = (f"chapter-{next_n}.html", f"Ch. {next_n} {next_c['en']}")
    elif n == 142:
        nxt = ("chapter-143.html", "Ch. 143 door")
    else:
        nxt = ("chapter-143.html", "Ch. 143 door")
    return prev, nxt


def titled_lede(c):
    return f"{c['mag']}. VIZ dated {c['viz']}. The weekly word is printed."


def chapter_rooms():
    for c in CH:
        n = c["n"]
        prev, nxt = neighbor(n)
        source = (
            "The Wikipedia chapter list prints this English title and the Japanese word."
            if n <= 141
            else "Weekly Shōnen Jump 2027 issue 1’s table of contents prints 柳楽邸決戦 四. Wikipedia’s uncollected list still ends at 141 on this pass. The English column here follows the same rendering already used for 139–141."
        )
        extra_rooms = ""
        if n == 133:
            extra_rooms = ' House rooms: <a href="../characters/ibuki.html">Ibuki</a>, <a href="../characters/natsuki.html">Natsuki</a>, <a href="../world/misaka-brothers.html">the brothers</a>, <a href="../analysis/misaka-version-ii.html">Misaka Version II as a title</a>.'
        elif n == 134:
            extra_rooms = ' The word is a rank, not a house. File: <a href="../analysis/kengo-title.html">kengō as a title</a>.'
        elif n == 135:
            extra_rooms = ' The war book names the opening. File: <a href="../analysis/kaisen-title.html">開戦 as a title</a>.'
        elif n == 136:
            extra_rooms = ' The weekly word is the old island kings. File: <a href="../analysis/mikaboshi-title.html">Mikaboshi as a title</a>, <a href="../factions/mikaboshi.html">the clan</a>.'
        elif n == 137:
            extra_rooms = ' File: <a href="../analysis/fork-title.html">分岐 as a title</a>.'
        elif n == 138:
            extra_rooms = ' File: <a href="../analysis/heavy-charge-title.html">重責 as a title</a>.'
        elif n >= 139:
            extra_rooms = ' The villa is a printed place-name. File: <a href="../world/yagira-villa.html">Yagira Villa</a>, <a href="../world/yagira-battle.html">the battle desk</a>.'

        body = f"""
  <p>Read it official: {VIZ}. Chapter {n} is titled “{c['en']}” ({c['jp']}). VIZ’s listing is {c['viz']}. Weekly Shōnen Jump {c['year']} issue {c['issue']} went on sale {c['sale']}. This page files the printed weekly word. It is not a substitute and not a leak desk.</p>
  <h2>What we print</h2>
  <p>{source} Neighbor titles: <a href="{prev[0]}">{prev[1]}</a>, then <a href="{nxt[0]}">{nxt[1]}</a>.{extra_rooms}</p>
  <p>We do not recap the panels here. Official reading stays on VIZ and MANGA Plus. Fan titles stay off this page. A live week is still a publication door until the magazine, VIZ, MANGA Plus, or the Wikipedia chapter list prints the word. This one is printed.</p>
  <h2>This week on the register</h2>
  <p>Issue room: <a href="../fun/jump-{c['year']}-{c['issue']}.html">issue {c['issue']}</a>. Month desk: <a href="../fun/{'october' if 'October' in c['viz'] else 'november' if 'November' in c['viz'] else 'december'}-2026.html">{'October' if 'October' in c['viz'] else 'November' if 'November' in c['viz'] else 'December'} 2026</a>. The first Enchanted Blade is still unnamed on this desk. Irishima 118–120 remain table-only.</p>
    {related([
        prev, nxt,
        (f"../fun/jump-{c['year']}-{c['issue']}.html", f"Issue {c['issue']}"),
        ("chapters.html", "Index"),
        ("part-2.html", "Part 2"),
        ("../guide/current-week.html", "Current week"),
        ("publication.html", "Publication"),
        ("../guide/december-update.html", "December update"),
    ])}
"""
        write_long(
            f"manga/chapter-{n}.html",
            f"Kagurabachi Chapter {n} “{c['en']}”",
            f"Kagurabachi chapter {n}, {c['en']} ({c['jp']}): {c['mag']}, VIZ {c['viz']}. Official reading on VIZ and MANGA Plus.",
            crumb_for(f"manga/chapter-{n}.html", f"Chapter {n}"),
            "the uncollected run · Seitei War / Part 2",
            f"Chapter {n} - “{c['en']}”",
            c["jp"],
            titled_lede(c),
            body,
            overwrite=True,
        )

    body143 = f"""
  <p>Read it official when it lands: {VIZ}. Chapter 143 was due Weekly Shōnen Jump 2027 issue 2, on sale 14 December 2026. The official Kagurabachi account announced a skip for production circumstances. The chapter moves to the combined 2027 issues 3–4, on sale 21 December 2026. This page is a publication door. We do not invent the title or the panels.</p>
  <p>Chapter 142 is <a href="chapter-142.html">Battle at Yagira Villa, Part 4</a> (柳楽邸決戦 四). The skip note: <a href="../fun/december-2026-rest.html">December 2026 rest</a>. Issue rooms: <a href="../fun/jump-2027-2.html">issue 2</a>, <a href="../fun/jump-2027-3-4.html">issues 3–4</a>.</p>
    {related([
        ("chapter-142.html", "Ch. 142"),
        ("../fun/december-2026-rest.html", "December rest"),
        ("../fun/jump-2027-2.html", "Issue 2"),
        ("../fun/jump-2027-3-4.html", "Issues 3–4"),
        ("../guide/current-week.html", "Current week"),
        ("publication.html", "Publication"),
        ("chapters.html", "Index"),
        ("part-2.html", "Part 2"),
    ])}
"""
    write_long(
        "manga/chapter-143.html",
        "Kagurabachi Chapter 143 | Jump 2027 Issues 3–4",
        "Chapter 143’s magazine door: skipped from Jump 2027 #2 (14 December 2026) to combined issues 3–4 (21 December 2026). Title not printed on this desk.",
        crumb_for("manga/chapter-143.html", "Chapter 143’s door"),
        "Jump 3–4 · door",
        "Chapter 143’s door",
        "第143話",
        "A moved date. Not a weekly title. We will not invent one.",
        body143,
        overwrite=True,
    )


def issue_rooms():
    for c in CH:
        prev = next((x for x in CH if x["n"] == c["n"] - 1), None)
        nxt = next((x for x in CH if x["n"] == c["n"] + 1), None)
        prev_line = (
            f"Prior printed word: <a href=\"../manga/chapter-{prev['n']}.html\">{prev['en']}</a>."
            if prev
            else "Prior printed word: <a href=\"../manga/chapter-132.html\">Misaka</a>."
        )
        next_line = (
            f"Next magazine: <a href=\"../manga/chapter-{nxt['n']}.html\">chapter {nxt['n']}</a>."
            if nxt
            else "Next magazine: <a href=\"../manga/chapter-143.html\">chapter 143’s door</a>, after the official skip."
        )
        page(
            f"fun/jump-{c['year']}-{c['issue']}.html",
            f"Jump {c['year']} Issue {c['issue']} | Chapter {c['n']} {c['en']}",
            f"Weekly Shōnen Jump {c['year']} #{c['issue']}, on sale {c['sale']}, holds chapter {c['n']}, {c['en']} ({c['jp']}).",
            f"Fun · #{c['issue']}",
            f"Jump {c['year']} issue {c['issue']}",
            f"{c['year']}年{c['issue']}号",
            f"{c['sale']}. A date and a printed weekly word.",
            [
                (
                    "The magazine",
                    [
                        f"Issue {c['issue']} holds <a href=\"../manga/chapter-{c['n']}.html\">{c['en']}</a> ({c['jp']}). VIZ’s Sunday window is {c['viz']}. Japan sale is {c['sale']}. {prev_line} {next_line}",
                        "We do not recap the panels. Official reading stays VIZ / MANGA Plus.",
                    ],
                )
            ],
            [
                (f"../manga/chapter-{c['n']}.html", f"Ch. {c['n']}"),
                ("december-2026.html", "December"),
                ("november-2026.html", "November"),
                ("october-2026.html", "October"),
                ("hiatus.html", "Rests"),
                ("index.html", "Fun"),
            ],
            overwrite=True,
        )

    page(
        "fun/jump-2027-2.html",
        "Jump 2027 Issue 2 | Chapter 143 Skipped",
        "Weekly Shōnen Jump 2027 #2, on sale 14 December 2026, does not hold Kagurabachi. Official skip for production circumstances.",
        "Fun · #2",
        "Jump 2027 issue 2",
        "2027年2号",
        "14 December 2026. A magazine without this serial.",
        [
            (
                "The skip",
                [
                    "The official Kagurabachi account announced on 9 December 2026 that the chapter planned for Jump 2027 issue 2 (14 December sale) would rest for production circumstances. The continuation is the combined 3–4 issue on 21 December 2026.",
                    "Prior printed word: <a href=\"../manga/chapter-142.html\">chapter 142</a>. Door: <a href=\"../manga/chapter-143.html\">chapter 143</a>. Rest desk: <a href=\"december-2026-rest.html\">December rest</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-143.html", "Ch. 143 door"),
            ("jump-2027-3-4.html", "Issues 3–4"),
            ("december-2026-rest.html", "December rest"),
            ("jump-2027-1.html", "Issue 1"),
            ("hiatus.html", "Rests"),
            ("index.html", "Fun"),
        ],
        overwrite=True,
    )
    page(
        "fun/jump-2027-3-4.html",
        "Jump 2027 Issues 3–4 | Chapter 143’s Date",
        "Weekly Shōnen Jump 2027 combined issues 3–4, on sale 21 December 2026, is chapter 143’s moved magazine date.",
        "Fun · 3·4",
        "Jump 2027 issues 3–4",
        "2027年3・4合併号",
        "21 December 2026. A combined magazine. A moved chapter.",
        [
            (
                "The combined issue",
                [
                    "After the official skip from issue 2, chapter 143 is due the combined 3–4 magazine, on sale 21 December 2026. Title not printed on this desk. Door: <a href=\"../manga/chapter-143.html\">chapter 143</a>.",
                    "New Year combined issues are a Jump calendar fact, not a cancellation. See <a href=\"december-2026-rest.html\">the December rest</a> and <a href=\"hiatus.html\">earlier rests</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-143.html", "Ch. 143 door"),
            ("jump-2027-2.html", "Issue 2"),
            ("december-2026-rest.html", "December rest"),
            ("hiatus.html", "Rests"),
            ("index.html", "Fun"),
        ],
        overwrite=True,
    )


def month_desks():
    page(
        "fun/november-2026.html",
        "November 2026 | Fork to Yagira | Kagurabachi",
        "November 2026 on the Kagurabachi desk: Fork, Heavy Charge, and the Yagira Villa battle titles, plus English volume 9.",
        "Fun · 11月",
        "November 2026",
        "2026年11月",
        "A fork, a charge, then a villa with a numbered fight.",
        [
            (
                "What is already printed",
                [
                    "November holds <a href=\"../manga/chapter-137.html\">Fork</a> (1 Nov), <a href=\"../manga/chapter-138.html\">Heavy Charge</a> (8 Nov), <a href=\"../manga/chapter-139.html\">Battle at Yagira Villa</a> (15 Nov), <a href=\"../manga/chapter-140.html\">Part 2</a> (22 Nov), and <a href=\"../manga/chapter-141.html\">Part 3</a> (29 Nov, Jump 2026 #53).",
                    "English volume 9 was listed for 3 November 2026 and is now a released spine on this desk. Japanese volume 13 is solicited for 28 December 2026. Cypic’s April 2027 series is unchanged.",
                ],
            )
        ],
        [
            ("../manga/chapter-137.html", "Fork"),
            ("../world/yagira-villa.html", "Yagira Villa"),
            ("december-2026.html", "December"),
            ("october-2026.html", "October"),
            ("../collectibles/english-volume-9.html", "EN vol. 9"),
            ("../guide/december-update.html", "December update"),
        ],
        overwrite=True,
    )
    page(
        "fun/december-2026.html",
        "December 2026 | Chapter 142 and a skip | Kagurabachi",
        "December 2026 on the Kagurabachi desk: chapter 142 in Jump 2027 #1, an official skip in #2, chapter 143 due combined 3–4, volume 13 solicited 28 December.",
        "Fun · 12月",
        "December 2026",
        "2026年12月",
        "A numbered villa fight, then a production rest, then a spine.",
        [
            (
                "What is already printed",
                [
                    "<a href=\"../manga/chapter-142.html\">Chapter 142</a>, Battle at Yagira Villa, Part 4, is live (VIZ 6 December 2026, Jump 2027 #1 on sale 7 December). Chapter 143 skipped Jump 2027 #2 and is due combined 3–4 on 21 December. Volume 13 is on the Jump comics calendar for 28 December 2026, ISBN 978-4-08-885319-2. Title of that book is not printed here.",
                    "Wikipedia restates circulation over 4.5 million by October 2026. Official anime window remains April 2027, Cypic. No first-episode clock is printed on the official anime site.",
                ],
            )
        ],
        [
            ("../manga/chapter-142.html", "Ch. 142"),
            ("december-2026-rest.html", "The skip"),
            ("../manga/volume-13.html", "Volume 13"),
            ("november-2026.html", "November"),
            ("../guide/december-update.html", "December update"),
            ("circulation.html", "Circulation"),
        ],
        overwrite=True,
    )
    page(
        "fun/october-2026.html",
        "October 2026 | Misaka through Mikaboshi | Kagurabachi",
        "October 2026 on the Kagurabachi desk: Misaka, Misaka Version II, Masters of the Sword, The War Begins, Mikaboshi.",
        "Fun · 10月",
        "October 2026",
        "2026年10月",
        "A house, a second house, a rank, a war, a clan name.",
        [
            (
                "What is already printed",
                [
                    "October holds <a href=\"../manga/chapter-132.html\">Misaka</a>, <a href=\"../manga/chapter-133.html\">Misaka Version II</a>, <a href=\"../manga/chapter-134.html\">Masters of the Sword</a>, <a href=\"../manga/chapter-135.html\">The War Begins</a>, and <a href=\"../manga/chapter-136.html\">Mikaboshi</a>. Wikipedia later restates circulation over 4.5 million in this month.",
                    "Volume 12 is already on Japanese shelves (4 September 2026). Volume 13 is a December object. English volume 9 was still ahead in this month.",
                ],
            )
        ],
        [
            ("../manga/chapter-132.html", "Misaka"),
            ("../manga/chapter-136.html", "Mikaboshi"),
            ("november-2026.html", "November"),
            ("jump-2026-45.html", "Issue 45"),
            ("circulation.html", "Circulation"),
            ("../guide/december-update.html", "December update"),
        ],
        overwrite=True,
    )
    page(
        "fun/december-2026-rest.html",
        "December 2026 Rest | Chapter 143 Moved",
        "Kagurabachi skipped Weekly Shōnen Jump 2027 issue 2 (14 December 2026) for production circumstances. Chapter 143 moves to combined issues 3–4 on 21 December.",
        "Fun · 休載",
        "December 2026 rest",
        "2026年12月休載",
        "A production skip. Not a cancellation. Not a health notice.",
        [
            (
                "What the official account printed",
                [
                    "On 9 December 2026 the official Kagurabachi account announced that the chapter planned for Jump 2027 issue 2 (14 December sale) would rest for production circumstances. The continuation is Jump 2027 combined issues 3–4, on sale 21 December 2026.",
                    "This is a different rest from the 2026 smelting month and from the September health skip. File those on <a href=\"hiatus.html\">the 2026 rest</a> and <a href=\"september-2026-rest.html\">September 2026</a>. Door: <a href=\"../manga/chapter-143.html\">chapter 143</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-143.html", "Ch. 143 door"),
            ("jump-2027-2.html", "Issue 2"),
            ("jump-2027-3-4.html", "Issues 3–4"),
            ("hiatus.html", "Earlier rests"),
            ("september-2026-rest.html", "September rest"),
            ("december-2026.html", "December"),
        ],
        overwrite=True,
    )


def volume_and_guide():
    page(
        "manga/volume-13.html",
        "Kagurabachi Volume 13 | Jump Comics 28 December 2026",
        "Kagurabachi volume 13 is on the Jump comics calendar for 28 December 2026, ISBN 978-4-08-885319-2. Title not printed on this desk.",
        "Manga · 13",
        "Volume 13",
        "第13巻",
        "A date and an ISBN. Not a jacket title.",
        [
            (
                "What Shueisha listed",
                [
                    "The Weekly Shōnen Jump official comics calendar lists カグラバチ【13】 for Monday 28 December 2026. ISBN 978-4-08-885319-2. List price circulating with that ISBN is 572 yen including tax. The printed title of the spine is not on this desk. We do not invent one from blogs.",
                    "Volume 12 (4 September 2026, ISBN 978-4-08-885177-8) remains the last released Japanese book until the 28th. Uncollected after 12 still starts at chapter 114. English volume 9 is out; English 10 is listed for 2 February 2027.",
                ],
            )
        ],
        [
            ("volume-12.html", "Volume 12"),
            ("uncollected-after-12.html", "Uncollected"),
            ("volumes.html", "Volume guide"),
            ("../fun/december-2026.html", "December"),
            ("publication.html", "Publication"),
            ("index.html", "Manga"),
        ],
        overwrite=True,
    )
    page(
        "manga/volume-13-door.html",
        "Kagurabachi Volume 13 | The Solicitation is a Date",
        "Volume 13 is no longer an empty door. Jump’s comics calendar prints 28 December 2026 and ISBN 978-4-08-885319-2.",
        "Manga · 13",
        "Volume 13’s door",
        "第13巻",
        "The door became a date. The jacket title is still not here.",
        [
            (
                "Moved to the volume room",
                [
                    "This page used to wait on Shueisha. The Jump comics calendar now prints the date. Full filing: <a href=\"volume-13.html\">volume 13</a>. We still will not invent the spine title.",
                ],
            )
        ],
        [
            ("volume-13.html", "Volume 13"),
            ("volume-12.html", "Volume 12"),
            ("uncollected-after-12.html", "Uncollected"),
            ("volumes.html", "Guide"),
        ],
        overwrite=True,
    )
    page(
        "guide/december-update.html",
        "December 2026 Update | Kagurabachi Archive",
        "What this archive refreshed in December 2026: titled rooms through 142, a 143 door after the official skip, volume 13’s date, 4.5 million circulation, leftover Mikaboshi rooms.",
        "Guide · 更新",
        "December update",
        "十二月の更新",
        "The doors became titles. The next issue is a door again.",
        [
            (
                "What changed",
                [
                    "Wikipedia’s chapter list now prints 133–141. Jump 2027 issue 1’s table of contents prints 142 as 柳楽邸決戦 四. Chapter 143 is a moved door after the 9 December official skip. Serialized count on the homepage is 142. Volume 13 is dated 28 December 2026. Circulation adds Wikipedia’s October 2026 restatement: over 4.5 million.",
                    "New leftover rooms: Yagira Villa, the six Mikaboshi guardians, titled-week essays, November and December month desks. Same folders. Same voice. Fan titles stay off.",
                ],
            )
        ],
        [
            ("current-week.html", "Current week"),
            ("updates.html", "Updates"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("../manga/volume-13.html", "Volume 13"),
            ("../fun/december-2026-rest.html", "December rest"),
            ("index.html", "Guide"),
        ],
        overwrite=True,
    )
    page(
        "guide/december-desk.html",
        "December 2026 Desk | What This Archive Knows",
        "Titled through 142. Door 143 for 21 December. Volume 13 dated. Anime still April 2027 with no first-episode clock.",
        "Guide · 机",
        "December desk",
        "十二月の机",
        "A villa in four numbered weeks, then a rest, then a spine.",
        [
            (
                "On this pass",
                [
                    "Titled through 142. Door 143 for combined Jump 2027 3–4. Wikipedia still silent on 142’s English subtitle; the Japanese word is the magazine ToC. Volume 13 ISBN and date are on the Jump comics calendar. Official anime site still says April 2027. We do not print rumor clocks.",
                ],
            )
        ],
        [
            ("december-update.html", "December update"),
            ("current-week.html", "Current week"),
            ("october-desk.html", "October desk"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("updates.html", "Updates"),
        ],
        overwrite=True,
    )
    page(
        "guide/current-week.html",
        "Current Week | Kagurabachi Chapter 142",
        "As of 10 December 2026: chapter 142 is live. Chapter 143 skipped Jump 2027 #2 and is due combined 3–4 on 21 December.",
        "Guide · 今週",
        "Current week",
        "今週",
        "Part 4 of the villa is printed. The next magazine is not.",
        [
            (
                "As of 10 December 2026",
                [
                    "Latest titled room: <a href=\"../manga/chapter-142.html\">chapter 142, Battle at Yagira Villa, Part 4</a> (柳楽邸決戦 四), Jump 2027 #1, VIZ 6 December 2026. Next magazine: <a href=\"../manga/chapter-143.html\">chapter 143’s door</a>, moved to Jump 2027 combined 3–4 (21 December 2026) after the official production skip.",
                    "Wikipedia’s chapter list is titled through 141. Jump ToC supplies 142’s Japanese word. Volume 13 is dated 28 December 2026. Official chapters live on VIZ and MANGA Plus. Do not use this page as a leak desk.",
                ],
            )
        ],
        [
            ("../manga/chapter-142.html", "Ch. 142"),
            ("../manga/chapter-143.html", "143 door"),
            ("../fun/december-2026-rest.html", "The skip"),
            ("december-update.html", "December update"),
            ("reading-order.html", "How to read"),
            ("index.html", "Guide"),
        ],
        overwrite=True,
    )


def analysis_rooms():
    page(
        "analysis/misaka-version-ii.html",
        "Misaka Version II | Chapter 133 as a Title",
        "Kagurabachi chapter 133 is titled Misaka Version II (巳坂二号). A house name with a number. Not a recap.",
        "Essays · 巳坂二号",
        "Misaka Version II",
        "巳坂二号",
        "The house comes back with a serial number.",
        [
            (
                "A numbered house",
                [
                    "Chapter 132 is <a href=\"../manga/chapter-132.html\">Misaka</a>. Chapter 133 is <a href=\"../manga/chapter-133.html\">Misaka Version II</a> (巳坂二号). Wikipedia prints both. This desk does not decide whether 二号 is Natsuki, a second Ibuki week, or a kit name. It files the printed word.",
                    "Earlier name-weeks: <a href=\"named-person-titles.html\">chapters named for people</a>. The un-numbered house: <a href=\"misaka-title.html\">Misaka as a title</a>. Brothers: <a href=\"../world/misaka-brothers.html\">the brothers</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-133.html", "Ch. 133"),
            ("misaka-title.html", "Misaka as a title"),
            ("named-person-titles.html", "Name-weeks"),
            ("../characters/natsuki.html", "Natsuki"),
            ("../world/misaka-brothers.html", "Brothers"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/kengo-title.html",
        "Masters of the Sword | Chapter 134 剣豪",
        "Kagurabachi chapter 134 is titled Masters of the Sword (剣豪). A rank-week, not a recap.",
        "Essays · 剣豪",
        "Masters of the Sword",
        "剣豪",
        "The magazine names a class of fighter.",
        [
            (
                "A rank, not a house",
                [
                    "<a href=\"../manga/chapter-134.html\">Chapter 134</a> prints 剣豪. English Wikipedia renders Masters of the Sword. The war book has already named swordsmen as a group (chapter 92, The Swordsmen). This week names the masters. We do not recap who stands in the panel.",
                    "Neighbor titles: <a href=\"../manga/chapter-133.html\">Misaka Version II</a>, then <a href=\"../manga/chapter-135.html\">The War Begins</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-134.html", "Ch. 134"),
            ("named-person-titles.html", "Name-weeks"),
            ("../manga/chapter-135.html", "The War Begins"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/kaisen-title.html",
        "The War Begins | Chapter 135 開戦",
        "Kagurabachi chapter 135 is titled The War Begins (開戦). Part 2 names the opening.",
        "Essays · 開戦",
        "The War Begins",
        "開戦",
        "The war book finally uses the word begin.",
        [
            (
                "A start that is not chapter 1",
                [
                    "Part 2 opened on <a href=\"../manga/chapter-116.html\">Princess</a>. The talks, the kiln, Misaka, then <a href=\"../manga/chapter-135.html\">The War Begins</a>. 開戦 is a magazine word, not a recap of Irishima’s first charge. The Seitei War as a frame: <a href=\"../arcs/seitei-war.html\">the arc</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-135.html", "Ch. 135"),
            ("../arcs/seitei-war.html", "Seitei War"),
            ("../manga/part-2.html", "Part 2"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/mikaboshi-title.html",
        "Mikaboshi as a Title | Chapter 136",
        "Kagurabachi chapter 136 is titled Mikaboshi (箕加星). The weekly word is the clan already filed on this desk.",
        "Essays · 箕加星",
        "Mikaboshi as a title",
        "箕加星",
        "A faction name used as a chapter name.",
        [
            (
                "Clan week",
                [
                    "Chapter 123 is Chiaki. Chapter 132 is Misaka. Chapter 136 is <a href=\"../manga/chapter-136.html\">Mikaboshi</a>. The English and Japanese match the clan page. This is a name-week for a people, not a single person. Clan room: <a href=\"../factions/mikaboshi.html\">Mikaboshi</a>. Guardians: <a href=\"../world/six-guardians.html\">the six</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-136.html", "Ch. 136"),
            ("../factions/mikaboshi.html", "The clan"),
            ("../world/six-guardians.html", "Six guardians"),
            ("named-person-titles.html", "Name-weeks"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/fork-title.html",
        "Fork | Chapter 137 分岐",
        "Kagurabachi chapter 137 is titled Fork (分岐). A junction-week. Not a recap of the panels.",
        "Essays · 分岐",
        "Fork",
        "分岐",
        "The magazine names a split.",
        [
            (
                "A junction",
                [
                    "<a href=\"../manga/chapter-137.html\">Chapter 137</a> prints 分岐. Wikipedia’s English is Fork. This desk files the word. It does not narrate which road the war book takes. Neighbor: <a href=\"../manga/chapter-136.html\">Mikaboshi</a>, then <a href=\"../manga/chapter-138.html\">Heavy Charge</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-137.html", "Ch. 137"),
            ("../manga/chapter-138.html", "Heavy Charge"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/heavy-charge-title.html",
        "Heavy Charge | Chapter 138 重責",
        "Kagurabachi chapter 138 is titled Heavy Charge (重責). A duty-week before the villa fight.",
        "Essays · 重責",
        "Heavy Charge",
        "重責",
        "Weight, then a villa.",
        [
            (
                "Duty before the house",
                [
                    "<a href=\"../manga/chapter-138.html\">Chapter 138</a> prints 重責. Wikipedia’s English is Heavy Charge. The next three (then four) weeks name a villa battle. This page is the duty-week, not the fight desk. Fight desk: <a href=\"../world/yagira-battle.html\">Yagira</a>.",
                ],
            )
        ],
        [
            ("../manga/chapter-138.html", "Ch. 138"),
            ("../world/yagira-battle.html", "Yagira battle"),
            ("../manga/chapter-139.html", "Ch. 139"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/titles-through-142.html",
        "Titles through 142 | Kagurabachi Chapter List",
        "Printed Kagurabachi weekly titles through chapter 142, Battle at Yagira Villa, Part 4. 118–120 stay table-only.",
        "Essays · 題",
        "Titles through 142",
        "第142話まで",
        "The spoken catalog, extended past Misaka.",
        [
            (
                "What this list adds",
                [
                    "<a href=\"titles-through-132.html\">Titles through 132</a> stopped at Misaka. This page adds the Wikipedia stretch 133–141 and Jump ToC 142. 118–120 stay table-only. Chapter 143 is not a title here.",
                    "133 Misaka Version II. 134 Masters of the Sword. 135 The War Begins. 136 Mikaboshi. 137 Fork. 138 Heavy Charge. 139–142 Battle at Yagira Villa, Parts 1–4.",
                ],
            )
        ],
        [
            ("titles-through-132.html", "Through 132"),
            ("../manga/chapters.html", "Chapter index"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("named-person-titles.html", "Name-weeks"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )
    page(
        "analysis/live-untitled.html",
        "Live Untitled | When This Desk Waits",
        "A live untitled week is a publication door. Chapter 142 is titled from Jump ToC. Chapter 143 is the current door.",
        "Essays · 無題",
        "Live untitled",
        "無題の週",
        "We wait on the magazine, not on recap blogs.",
        [
            (
                "The rule",
                [
                    "Fan titles stay off until VIZ, MANGA Plus, Jump official, or the Wikipedia chapter list prints one. Chapter 133 sat live-untitled in October. It is titled now. Chapter 142’s Japanese word is the Jump ToC. Chapter 143 is the door.",
                ],
            )
        ],
        [
            ("../manga/chapter-143.html", "Ch. 143 door"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("titles-through-142.html", "Through 142"),
            ("index.html", "Essays"),
        ],
        overwrite=True,
    )


def world_rooms():
    page(
        "world/yagira-villa.html",
        "Yagira Villa | 柳楽邸 in Kagurabachi",
        "Yagira Villa (柳楽邸) is the place-name in Kagurabachi chapters 139–142. This desk files the printed house, not a recap of the fight.",
        "World · 柳楽邸",
        "Yagira Villa",
        "柳楽邸",
        "A house name that ate four magazine weeks.",
        [
            (
                "A printed place",
                [
                    "Chapters 139–142 are titled Battle at Yagira Villa and three numbered sequels. Japanese is 柳楽邸決戦, then 弐, 参, and 四. This room is the house. The fight desk is <a href=\"yagira-battle.html\">the battle</a>. We do not invent who Yagira is. The magazine named a villa. The register has the kanji.",
                    "Part 2 still runs from <a href=\"../manga/part-2.html\">Princess</a>. Irishima is a different island. Kitakyushu is a different house. This is a third place-name on the war book’s map.",
                ],
            )
        ],
        [
            ("yagira-battle.html", "The battle"),
            ("../manga/chapter-139.html", "Ch. 139"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("irishima.html", "Irishima"),
            ("kitakyushu.html", "Kitakyushu"),
            ("index.html", "World"),
        ],
        overwrite=True,
    )
    page(
        "world/yagira-battle.html",
        "Battle at Yagira Villa | Chapters 139–142",
        "Kagurabachi chapters 139–142 are a numbered villa fight: 柳楽邸決戦 through 柳楽邸決戦 四. Official reading on VIZ and MANGA Plus.",
        "World · 決戦",
        "Battle at Yagira Villa",
        "柳楽邸決戦",
        "Four weekly words. One house. No panel recap.",
        [
            (
                "The numbered run",
                [
                    "139 Battle at Yagira Villa. 140 Part 2. 141 Part 3. 142 Part 4. Wikipedia lists 139–141. Jump 2027 #1’s ToC prints 142 as 柳楽邸決戦 四. This desk does not recap the panels. It files the sequence so the chapter index is not four anonymous doors.",
                    "Place: <a href=\"yagira-villa.html\">the villa</a>. Duty-week before it: <a href=\"../analysis/heavy-charge-title.html\">Heavy Charge</a>. Battles catalog: <a href=\"battles.html\">battles</a>.",
                ],
            )
        ],
        [
            ("yagira-villa.html", "The villa"),
            ("battles.html", "Battles"),
            ("../manga/chapter-139.html", "Ch. 139"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("../arcs/seitei-war.html", "Seitei War"),
            ("index.html", "World"),
        ],
        overwrite=True,
    )
    page(
        "world/six-guardians.html",
        "Mikaboshi Six Guardians | Ariu, Shurin, Ra, Zukon, Yukifu, Bansoro",
        "Wikipedia’s Kagurabachi roster names six Mikaboshi guardians. Ariu is the crown prince. The other five now have rooms on this desk.",
        "World · 六人",
        "Six guardians",
        "六守護",
        "A royal six. Sumika and Datenseki in common.",
        [
            (
                "Who is named",
                [
                    "Ariu, crown prince. Shurin, albino prince and Ariu’s younger brother. Ra, tall and slender. Zukon, gleeful, black diamond visor. Yukifu, loyal and overconfident. Bansoro, rebreather mask and black gas. All six use Sumika. All six live with Datenseki.",
                    "Clan: <a href=\"../factions/mikaboshi.html\">Mikaboshi</a>. Insect kit: <a href=\"sumika.html\">Sumika</a>. Individual rooms: <a href=\"../characters/ariu.html\">Ariu</a>, <a href=\"../characters/shurin.html\">Shurin</a>, <a href=\"../characters/ra.html\">Ra</a>, <a href=\"../characters/zukon.html\">Zukon</a>, <a href=\"../characters/yukifu.html\">Yukifu</a>, <a href=\"../characters/bansoro.html\">Bansoro</a>.",
                ],
            )
        ],
        [
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("sumika.html", "Sumika"),
            ("../characters/ariu.html", "Ariu"),
            ("../characters/shurin.html", "Shurin"),
            ("insect-kit.html", "Insect kit"),
            ("index.html", "World"),
        ],
        overwrite=True,
    )
    page(
        "world/present.html",
        "Kagurabachi Present Tense | December 2026",
        "The Kagurabachi present tense on this desk: chapter 142 live, chapter 143 skipped, volume 13 dated 28 December 2026, anime April 2027.",
        "World · 今",
        "Present tense",
        "現在",
        "A villa in four parts, a rest, a spine, an April.",
        [
            (
                "Clocks that are printed",
                [
                    "Serialized through 142. Door 143 for 21 December 2026. Twelve Japanese volumes out; 13 solicited 28 December. Circulation: over 4 million by April 2026 (Shueisha), over 4.5 million by October 2026 (Wikipedia restatement). Anime: April 2027, Cypic. No first-episode date on the official site.",
                ],
            )
        ],
        [
            ("../guide/current-week.html", "Current week"),
            ("../manga/volume-13.html", "Volume 13"),
            ("../fun/circulation.html", "Circulation"),
            ("../media/anime.html", "Anime"),
            ("index.html", "World"),
        ],
        overwrite=True,
    )


def character_rooms():
    page(
        "characters/shurin.html",
        "Shurin Mikaboshi | Albino Prince, Six Guardians",
        "Shurin Mikaboshi (守利无 箕加星) is Ariu’s younger brother, an albino Mikaboshi prince, and one of the clan’s six guardians. Sumika and shapeshifting.",
        "Characters · 箕加星",
        "Shurin Mikaboshi",
        "守利无 箕加星",
        "A prince who hides a face the bloodline did not expect.",
        [
            (
                "What is printed",
                [
                    "Shurin is an albino prince of the Mikaboshi, one of the six guardians, and <a href=\"ariu.html\">Ariu</a>’s younger brother. Wikipedia’s roster notes shame about that appearance among a pure-blooded people, a habit of hiding it, and a drive to prove the bloodline by knowing the Sorcery Bureau. He uses Sumika and a shapeshifting sorcery. Like the rest of the clan he can live with Datenseki.",
                    "We do not recap later panels. Clan: <a href=\"../factions/mikaboshi.html\">Mikaboshi</a>. The six: <a href=\"../world/six-guardians.html\">guardians</a>. Insect kit: <a href=\"../world/sumika.html\">Sumika</a>. Pair: <a href=\"ariu-and-shurin.html\">Ariu and Shurin</a>.",
                ],
            )
        ],
        [
            ("ariu.html", "Ariu"),
            ("ariu-and-shurin.html", "The brothers"),
            ("../world/six-guardians.html", "Six guardians"),
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("../world/sumika.html", "Sumika"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )
    page(
        "characters/ra.html",
        "Ra Mikaboshi | Six Guardians, Sumika",
        "Ra Mikaboshi (螺 箕加星) is one of the Mikaboshi six guardians: tall, slender, Sumika, Datenseki levitation.",
        "Characters · 箕加星",
        "Ra Mikaboshi",
        "螺 箕加星",
        "A tall guardian. Insect kit. Stone that lifts.",
        [
            (
                "What is printed",
                [
                    "Ra is a tall, slender Mikaboshi sorcerer and one of the six guardians. Sumika is printed. Datenseki lets the clan strengthen the body and levitate. This desk does not invent a personal art beyond that roster. Clan: <a href=\"../factions/mikaboshi.html\">Mikaboshi</a>. Six: <a href=\"../world/six-guardians.html\">guardians</a>.",
                ],
            )
        ],
        [
            ("../world/six-guardians.html", "Six guardians"),
            ("ariu.html", "Ariu"),
            ("shurin.html", "Shurin"),
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )
    page(
        "characters/zukon.html",
        "Zukon Mikaboshi | Six Guardians, Diamond Visor",
        "Zukon Mikaboshi (不昆 箕加星) is a gleeful Mikaboshi guardian with a black diamond hat visor. Sumika and Datenseki levitation.",
        "Characters · 箕加星",
        "Zukon Mikaboshi",
        "不昆 箕加星",
        "Gleeful. A visor. The same stone as the princes.",
        [
            (
                "What is printed",
                [
                    "Zukon is named among the six guardians as gleeful, wearing a black diamond hat visor. Sumika is shared. Datenseki levitation is shared. This is a roster room, not a fight recap. Six: <a href=\"../world/six-guardians.html\">guardians</a>.",
                ],
            )
        ],
        [
            ("../world/six-guardians.html", "Six guardians"),
            ("ra.html", "Ra"),
            ("yukifu.html", "Yukifu"),
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )
    page(
        "characters/yukifu.html",
        "Yukifu Mikaboshi | Six Guardians",
        "Yukifu Mikaboshi (行浮 箕加星) is a loyal, overconfident Mikaboshi guardian. Sumika and Datenseki.",
        "Characters · 箕加星",
        "Yukifu Mikaboshi",
        "行浮 箕加星",
        "Loyalty and overconfidence, filed as a roster line.",
        [
            (
                "What is printed",
                [
                    "Yukifu is named loyal and overconfident among the six. Sumika and Datenseki body-work are the shared kit. Individual rooms exist so the clan page is not six names in one sentence. Six: <a href=\"../world/six-guardians.html\">guardians</a>.",
                ],
            )
        ],
        [
            ("../world/six-guardians.html", "Six guardians"),
            ("zukon.html", "Zukon"),
            ("bansoro.html", "Bansoro"),
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )
    page(
        "characters/bansoro.html",
        "Bansoro Mikaboshi | Rebreather Mask, Six Guardians",
        "Bansoro Mikaboshi (万其郎 箕加星) is a composed Mikaboshi guardian whose pointed rebreather mask emits black gas. Sumika and Datenseki.",
        "Characters · 箕加星",
        "Bansoro Mikaboshi",
        "万其郎 箕加星",
        "A mask that looks like a gas mask. Black gas. Same stone.",
        [
            (
                "What is printed",
                [
                    "Bansoro is cool and composed among the six. He wears a pointed rebreather mask that resembles a gas mask and emits black gas. Sumika is shared. Datenseki is shared. We do not recap Irishima panels here. Six: <a href=\"../world/six-guardians.html\">guardians</a>. Insect kit: <a href=\"../world/sumika.html\">Sumika</a>.",
                ],
            )
        ],
        [
            ("../world/six-guardians.html", "Six guardians"),
            ("yukifu.html", "Yukifu"),
            ("../world/sumika.html", "Sumika"),
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )
    page(
        "characters/ariu-and-shurin.html",
        "Ariu and Shurin | Mikaboshi Princes",
        "Ariu Mikaboshi is the crown prince. Shurin is his younger brother, an albino guardian. A printed pair, not a shipping essay.",
        "Characters · 兄弟",
        "Ariu and Shurin",
        "亜利雨と守利无",
        "Two princes. One bloodline. Two faces the island did not treat the same.",
        [
            (
                "Printed jobs",
                [
                    "<a href=\"ariu.html\">Ariu</a> is the crown prince, insect constructs, poisoned air, a Datenseki-hardened body, and the man who kills Hiroto and Yoshinojo on Irishima. <a href=\"shurin.html\">Shurin</a> is the younger brother, albino, ashamed of a look the clan calls impure, gathering Bureau knowledge to prove the bloodline. Both are guardians. Both use Sumika.",
                    "This is a pair room in the same style as <a href=\"ibuki-and-natsuki.html\">Ibuki and Natsuki</a>: two siblings, one famous, one proving. We do not invent later-chapter jobs.",
                ],
            )
        ],
        [
            ("ariu.html", "Ariu"),
            ("shurin.html", "Shurin"),
            ("../world/six-guardians.html", "Six guardians"),
            ("ibuki-and-natsuki.html", "Misaka brothers"),
            ("../factions/mikaboshi.html", "Mikaboshi"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )
    page(
        "characters/natsuki-and-the-house.html",
        "Natsuki and the Misaka Title Weeks",
        "Chapters 132 and 133 print Misaka and Misaka Version II. Natsuki already has a room. This page files the house-weeks against the brother who kept training.",
        "Characters · 巳坂",
        "Natsuki and the house weeks",
        "奈ツ基と家名",
        "A family name used twice. A brother who is not the wartime weather sword.",
        [
            (
                "House, then Version II",
                [
                    "<a href=\"natsuki.html\">Natsuki Misaka</a> is Lightning Menace, Ibuki’s younger brother, the candidate who did not get Kumeyuri. <a href=\"../manga/chapter-132.html\">Chapter 132</a> is Misaka. <a href=\"../manga/chapter-133.html\">Chapter 133</a> is Misaka Version II. This desk will not decide that 二号 is Natsuki. It will put the titled weeks next to the brother already on the jacket of volume 10.",
                    "Brothers: <a href=\"../world/misaka-brothers.html\">the brothers</a>. Ibuki: <a href=\"ibuki.html\">Ibuki</a>. Title essay: <a href=\"../analysis/misaka-version-ii.html\">Version II</a>.",
                ],
            )
        ],
        [
            ("natsuki.html", "Natsuki"),
            ("ibuki.html", "Ibuki"),
            ("../manga/chapter-133.html", "Ch. 133"),
            ("../analysis/misaka-version-ii.html", "Version II"),
            ("../world/misaka-brothers.html", "Brothers"),
            ("index.html", "Characters"),
        ],
        overwrite=True,
    )


def leftover_rooms():
    page(
        "manga/titles-after-misaka.html",
        "Titles after Misaka | 133–142",
        "After Misaka the Wikipedia chapter list prints Misaka Version II through Battle at Yagira Villa, Part 3. Jump ToC prints Part 4.",
        "Manga · 題",
        "Titles after Misaka",
        "巳坂のあと",
        "The after is no longer a door. It is a list.",
        [
            (
                "The stretch",
                [
                    "133 Misaka Version II. 134 Masters of the Sword. 135 The War Begins. 136 Mikaboshi. 137 Fork. 138 Heavy Charge. 139–142 Battle at Yagira Villa, Parts 1–4. Chapter 143 is still a door. 118–120 stay table-only.",
                    "Catalog: <a href=\"../analysis/titles-through-142.html\">titles through 142</a>. Index: <a href=\"chapters.html\">chapters</a>.",
                ],
            )
        ],
        [
            ("chapter-133.html", "Ch. 133"),
            ("chapter-142.html", "Ch. 142"),
            ("../analysis/titles-through-142.html", "Through 142"),
            ("chapters.html", "Index"),
            ("part-2.html", "Part 2"),
        ],
        overwrite=True,
    )
    page(
        "manga/uncollected-after-12.html",
        "Uncollected after 12 | Chapters 114–142",
        "Volume 12 stopped at the war book’s door. The magazine ran 114–142. Volume 13 is dated 28 December 2026.",
        "Manga · 未収録",
        "Uncollected after 12",
        "12巻以後",
        "The tankōbon paused. The magazine did not. The next spine has a date.",
        [
            (
                "What is still weekly-only",
                [
                    "Volume 12 (4 September 2026, ISBN 978-4-08-885177-8) is the last released Japanese spine. Wikipedia’s volume map still lists 114 onward as not yet in tankōbon format. Volume 13 is solicited for 28 December 2026. Until that book is in hand, this leftover list runs 114–142.",
                    "114 Kunishige Rokuhira through 132 Misaka, then 133 Misaka Version II, 134 Masters of the Sword, 135 The War Begins, 136 Mikaboshi, 137 Fork, 138 Heavy Charge, 139–142 the Yagira Villa run. 118–120 stay table-only. 143 is a door.",
                ],
            )
        ],
        [
            ("volume-13.html", "Volume 13"),
            ("chapter-142.html", "Ch. 142"),
            ("part-2.html", "Part 2"),
            ("chapters.html", "Index"),
            ("volume-12.html", "Volume 12"),
            ("index.html", "Manga"),
        ],
        overwrite=True,
    )
    page(
        "factions/mikaboshi.html",
        "The Mikaboshi | Island Kings, Six Guardians",
        "The Mikaboshi are the old island kings of Kagurabachi. Chapter 136 uses the clan as a weekly title. Six guardians are now named on this desk.",
        "Factions · 箕加星",
        "Mikaboshi",
        "箕加星",
        "Irishima and a foothold. Datenseki as a body. A chapter that is only the name.",
        [
            (
                "Clan, title, six",
                [
                    "The Mikaboshi are the old island kings coming back for Datenseki. Ariu, crown prince, insect sorcery (Sumika), a body that can live with the stone. Japan wants the vein. They want Irishima and a foothold. Undersea habitat is Datenseki as architecture. Chapter 136 is titled Mikaboshi. The six guardians now have rooms: Ariu, Shurin, Ra, Zukon, Yukifu, Bansoro.",
                    "Island: <a href=\"../world/irishima.html\">Irishima</a>. Talks: <a href=\"../world/irishima-talks.html\">117–121</a>. Habitat: <a href=\"../world/undersea.html\">undersea</a>. Title-week: <a href=\"../analysis/mikaboshi-title.html\">Mikaboshi as a title</a>. Six: <a href=\"../world/six-guardians.html\">guardians</a>.",
                ],
            )
        ],
        [
            ("../world/irishima.html", "Irishima"),
            ("../world/six-guardians.html", "Six guardians"),
            ("../characters/ariu.html", "Ariu"),
            ("../manga/chapter-136.html", "Ch. 136"),
            ("../world/sumika.html", "Sumika"),
            ("index.html", "Factions"),
        ],
        overwrite=True,
    )
    page(
        "arcs/seitei-war-map.html",
        "Seitei War Chapter Map | 116–142",
        "Part 2 / Seitei War chapter map on this desk: Princess through Battle at Yagira Villa, Part 4. 118–120 stay unlinked.",
        "Story · 地図",
        "Seitei War chapter map",
        "斉廷戦争",
        "Talks, kiln, house, war, villa.",
        [
            (
                "The printed run",
                [
                    "116 Princess. 117 Talks. 118–120 table-only. 121 END. 122 Start. 123 Chiaki. 124 Powerless. 125–129 smelting through Ironworks. 130 I'm Fine!. 131 Tipping Point. 132 Misaka. 133 Misaka Version II. 134 Masters of the Sword. 135 The War Begins. 136 Mikaboshi. 137 Fork. 138 Heavy Charge. 139–142 Yagira Villa. 143 is a door.",
                    "Arc frame: <a href=\"seitei-war.html\">Seitei War</a>. Part 2 sentences: <a href=\"../manga/part-2.html\">the forge</a>.",
                ],
            )
        ],
        [
            ("seitei-war.html", "Seitei War"),
            ("../manga/part-2.html", "Part 2"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("../manga/chapters.html", "Index"),
            ("index.html", "Story"),
        ],
        overwrite=True,
    )
    page(
        "arcs/part-2-through-142.html",
        "Part 2 through 142 | Princess to Yagira",
        "Part 2 opens on chapter 116, Princess. It is titled through 142, Battle at Yagira Villa, Part 4. Chapter 143 is a door.",
        "Story · 第二部",
        "Part 2 through 142",
        "第二部",
        "A princess, talks, a kiln, a house name, a war word, a villa.",
        [
            (
                "Unfinished on purpose",
                [
                    "Part 2 is titled through 142. Chapter 143 is live-untitled as a door after the official skip. This page exists so “through 133” is not the last stamp. Map: <a href=\"seitei-war-map.html\">the chapter map</a>. Sentences: <a href=\"../manga/part-2.html\">Part 2</a>.",
                ],
            )
        ],
        [
            ("seitei-war-map.html", "Map"),
            ("part-2-through-133.html", "Through 133"),
            ("../manga/part-2.html", "Part 2"),
            ("../manga/chapter-142.html", "Ch. 142"),
            ("index.html", "Story"),
        ],
        overwrite=True,
    )
    page(
        "collectibles/volume-13-isbn.html",
        "Volume 13 ISBN | 978-4-08-885319-2",
        "Kagurabachi volume 13’s ISBN is 978-4-08-885319-2. Jump comics calendar date: 28 December 2026.",
        "Collectibles · ISBN",
        "Volume 13 ISBN",
        "13巻 ISBN",
        "A number you can order. Not a jacket.",
        [
            (
                "The barcode",
                [
                    "ISBN-13 978-4-08-885319-2. Jump Comics. カグラバチ 13. Calendar date on the Jump official new-release list: 28 December 2026. List price circulating with that ISBN: 572 yen including tax. Spine title not printed on this desk. Full room: <a href=\"../manga/volume-13.html\">volume 13</a>.",
                ],
            )
        ],
        [
            ("../manga/volume-13.html", "Volume 13"),
            ("../manga/volume-12.html", "Volume 12"),
            ("jump-comics.html", "Jump Comics"),
            ("index.html", "Collectibles"),
        ],
        overwrite=True,
    )
    page(
        "fun/jump-2027-year.html",
        "Jump 2027 | Kagurabachi in the New Number",
        "Weekly Shōnen Jump’s numbering flips to 2027 in December 2026. Chapter 142 is issue 1. Chapter 143 skips issue 2.",
        "Fun · 2027",
        "Jump 2027",
        "2027年",
        "The magazine year changed. The serial did not restart at 1.",
        [
            (
                "A numbering fact",
                [
                    "Jump 2026 issue 53 (30 November) held chapter 141. Jump 2027 issue 1 (7 December) held chapter 142. The chapter number does not reset. Issue 2 is the skip. Combined 3–4 is the door. File: <a href=\"jump-2027-1.html\">issue 1</a>, <a href=\"jump-2027-2.html\">issue 2</a>, <a href=\"jump-2027-3-4.html\">3–4</a>.",
                ],
            )
        ],
        [
            ("jump-2027-1.html", "Issue 1"),
            ("jump-2027-2.html", "Issue 2"),
            ("december-2026.html", "December"),
            ("year-2026.html", "2026"),
            ("index.html", "Fun"),
        ],
        overwrite=True,
    )
    page(
        "media/december-2026-anime.html",
        "Anime in December 2026 | Still April 2027",
        "As of December 2026 the Kagurabachi anime is still April 2027, Cypic. No first-episode date is printed on the official site.",
        "Media · アニメ",
        "Anime, December 2026",
        "2027年4月",
        "A season. Not a Saturday clock.",
        [
            (
                "What is official",
                [
                    "Cypic. Tetsuya Takeuchi. April 2027. Crunchyroll outside Japan. World-tour footage of the first twenty minutes of episode 1 was announced with the adaptation. This desk does not print rumor broadcast dates. How to watch: <a href=\"../guide/watch.html\">watch</a>. Main anime room: <a href=\"anime.html\">anime</a>.",
                ],
            )
        ],
        [
            ("anime.html", "Anime"),
            ("../guide/watch.html", "How to watch"),
            ("staff.html", "Staff"),
            ("index.html", "Media"),
        ],
        overwrite=True,
    )
    page(
        "fun/four-point-five.html",
        "4.5 Million | October 2026 Circulation",
        "Wikipedia restates Kagurabachi circulation over 4.5 million copies by October 2026. Shueisha’s prior restatement was over 4 million in April 2026.",
        "Fun · 部数",
        "4.5 million",
        "450万",
        "The meme predicted the opposite. The restated numbers kept moving.",
        [
            (
                "The next restatement",
                [
                    "This archive already files Shueisha’s April 2026 figure: over 4 million, including digital, with volume 11. Wikipedia’s series page now restates over 4.5 million by October 2026. We print that as a later restatement, not as a replacement for the Shueisha line. Full count: <a href=\"circulation.html\">circulation</a>.",
                ],
            )
        ],
        [
            ("circulation.html", "Circulation"),
            ("../manga/publication.html", "Publication"),
            ("meme.html", "Meme"),
            ("index.html", "Fun"),
        ],
        overwrite=True,
    )


def main():
    chapter_rooms()
    issue_rooms()
    month_desks()
    volume_and_guide()
    analysis_rooms()
    world_rooms()
    character_rooms()
    leftover_rooms()
    print("dec_update done")


if __name__ == "__main__":
    main()
