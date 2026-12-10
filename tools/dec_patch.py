#!/usr/bin/env python3
"""Patch hub pages for the December 2026 wave. Printed facts only. No em-dashes."""
from pathlib import Path

ROOT = Path("/workspace")

ROWS = (
    '<tr><td><a href="chapter-133.html">133</a></td><td>Misaka Version II</td><td>巳坂二号</td></tr>'
    '<tr><td><a href="chapter-134.html">134</a></td><td>Masters of the Sword</td><td>剣豪</td></tr>'
    '<tr><td><a href="chapter-135.html">135</a></td><td>The War Begins</td><td>開戦</td></tr>'
    '<tr><td><a href="chapter-136.html">136</a></td><td>Mikaboshi</td><td>箕加星</td></tr>'
    '<tr><td><a href="chapter-137.html">137</a></td><td>Fork</td><td>分岐</td></tr>'
    '<tr><td><a href="chapter-138.html">138</a></td><td>Heavy Charge</td><td>重責</td></tr>'
    '<tr><td><a href="chapter-139.html">139</a></td><td>Battle at Yagira Villa</td><td>柳楽邸決戦</td></tr>'
    '<tr><td><a href="chapter-140.html">140</a></td><td>Battle at Yagira Villa, Part 2</td><td>柳楽邸決戦 弐</td></tr>'
    '<tr><td><a href="chapter-141.html">141</a></td><td>Battle at Yagira Villa, Part 3</td><td>柳楽邸決戦 参</td></tr>'
    '<tr><td><a href="chapter-142.html">142</a></td><td>Battle at Yagira Villa, Part 4</td><td>柳楽邸決戦 四</td></tr>'
    '<tr><td><a href="chapter-143.html">143</a></td><td>Door here</td><td>第143話</td></tr>'
)


def sub(rel, old, new, required=True):
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    if old not in text:
        if required:
            raise SystemExit(f"missing snippet in {rel}: {old[:120]!r}")
        print("skip missing", rel, old[:60])
        return False
    path.write_text(text.replace(old, new), encoding="utf-8")
    print("patched", rel)
    return True


def main():
    sub(
        "index.html",
        "<div><b>133</b><span>serialized chapters</span></div>",
        "<div><b>142</b><span>serialized chapters</span></div>",
    )
    sub(
        "index.html",
        '      "dateModified": "2026-10-18",',
        '      "dateModified": "2026-12-10",',
    )
    sub(
        "index.html",
        '<a class="home-row is-lead" href="manga/chapter-133.html"><svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><use href="assets/marks.svg#chapter"/></svg><b>Latest chapter</b><small>Chapter 133. Spoilers past the early manga.</small></a>',
        '<a class="home-row is-lead" href="manga/chapter-142.html"><svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><use href="assets/marks.svg#chapter"/></svg><b>Latest chapter</b><small>Chapter 142. Spoilers past the early manga.</small></a>',
    )
    sub(
        "index.html",
        '<p class="home-more">Changelog notes, including the October desk and earlier waves of new pages, live on the <a href="guide/updates.html">updates page</a>.</p>',
        '<p class="home-more">Changelog notes, including the December desk and earlier waves of new pages, live on the <a href="guide/updates.html">updates page</a>.</p>',
    )
    sub(
        "index.html",
        '<p class="stat-source">Over 4 million copies by April 2026, Shueisha’s restated circulation. <a href="fun/circulation.html">The count, from 350,000 up</a>. <a href="manga/publication.html">Publication record</a>.</p>',
        '<p class="stat-source">Over 4 million by April 2026 (Shueisha). Over 4.5 million by October 2026 (Wikipedia restatement). <a href="fun/circulation.html">The count, from 350,000 up</a>. <a href="manga/publication.html">Publication record</a>.</p>',
    )

    sub(
        "js/site.js",
        '<li><a href="${R}manga/chapter-132.html">Chapter 132, Misaka</a></li>',
        '<li><a href="${R}manga/chapter-142.html">Chapter 142 (latest)</a></li>',
    )

    sub(
        "manga/chapters.html",
        '<tr><td><a href="chapter-133.html">133</a></td><td>Untitled here</td><td>第133話</td></tr></tbody></table>',
        ROWS + "</tbody></table>",
    )
    sub(
        "manga/chapters.html",
        "Chapter 133 is live on VIZ (4 October 2026) with no subtitle this desk will file. Chapter 134 is due Jump 2026 issue 46 (12 October 2026); we do not invent its title.",
        "Chapters 133–141 are titled on the Wikipedia chapter list. Chapter 142, Battle at Yagira Villa, Part 4 (柳楽邸決戦 四), is the Jump 2027 #1 ToC. Chapter 143 skipped issue 2 and is due combined 3–4 on 21 December 2026.",
    )
    sub(
        "manga/chapters.html",
        '<p><a href="../arcs/vs-sojo-map.html">Vs. Sojo 1–18</a>. <a href="../arcs/rakuzaichi-map.html">Rakuzaichi 19–46</a>. <a href="../arcs/sword-bearer-map.html">Sword Bearer 47–115</a>. <a href="../arcs/seitei-war-map.html">Seitei War 116–132</a>. 118–120 stay unlinked. 132 is Misaka. 133 is live untitled. 134 is a door.</p>',
        '<p><a href="../arcs/vs-sojo-map.html">Vs. Sojo 1–18</a>. <a href="../arcs/rakuzaichi-map.html">Rakuzaichi 19–46</a>. <a href="../arcs/sword-bearer-map.html">Sword Bearer 47–115</a>. <a href="../arcs/seitei-war-map.html">Seitei War 116–142</a>. 118–120 stay unlinked. 142 is Yagira Villa, Part 4. 143 is a door.</p>',
    )
    sub(
        "manga/chapters.html",
        "Kagurabachi Chapter Index | Titles from Mission to Misaka",
        "Kagurabachi Chapter Index | Titles from Mission to Yagira Villa",
        required=False,
    )
    sub(
        "manga/chapters.html",
        "“Tipping Point.” “Misaka.”",
        "“Tipping Point.” “Misaka.” “Misaka Version II.” “The War Begins.” “Mikaboshi.” “Battle at Yagira Villa.”",
        required=False,
    )

    sub(
        "guide/updates.html",
        """  <h2>October 2026</h2>
  <p>Chapter 132 is filed as Misaka. Chapter 133 is live on this desk without a subtitle. English volume dates and two more voice credits are in the <a href="october-update.html">October note</a>. What the desk knew on 7 October is the <a href="october-desk.html">October desk</a>. The magazine week is the <a href="current-week.html">current week</a>.</p>""",
        """  <h2>December 2026</h2>
  <p>Chapters 133–142 are titled rooms. Chapter 143 is a door after the official production skip. Volume 13 is dated 28 December 2026. Circulation adds Wikipedia’s 4.5 million restatement. The note is the <a href="december-update.html">December update</a>. What the desk knows on 10 December is the <a href="december-desk.html">December desk</a>. The magazine week is the <a href="current-week.html">current week</a>.</p>
  <h2>October 2026</h2>
  <p>Chapter 132 is filed as Misaka. Chapter 133 was live untitled on that pass; it is titled Misaka Version II now. English volume dates and two more voice credits are in the <a href="october-update.html">October note</a>. What the desk knew on 7 October is the <a href="october-desk.html">October desk</a>.</p>""",
    )

    sub(
        "fun/circulation.html",
        """    <li>April 2026: over 4 million in circulation</li>
  </ul>""",
        """    <li>April 2026: over 4 million in circulation</li>
    <li>October 2026: over 4.5 million (Wikipedia restatement)</li>
  </ul>""",
    )
    sub(
        "fun/circulation.html",
        "4 million · April 2026",
        "4.5 million · October 2026",
    )
    sub(
        "fun/circulation.html",
        "Eleven Japanese volumes by May 2026. Volume 12 released 4 September 2026.",
        "Eleven Japanese volumes by May 2026. Volume 12 released 4 September 2026. Volume 13 is on the Jump comics calendar for 28 December 2026.",
    )
    sub(
        "fun/circulation.html",
        "The restated numbers are the joke dying of sales.",
        "The restated numbers kept moving. The joke died of sales.",
    )

    sub(
        "world/battles.html",
        """      <h2>Seitei War / Part 2</h2>
      <p>The present-tense hunt closed around chapter 115. The war book opens on Irishima: talks, Chiaki’s foresight, Datenseki, a kiln Kunishige has not yet looked at. The fights here are still being drawn. Timeline: <a href="index.html">world</a>. Island: <a href="irishima.html">Irishima</a>. Commute: <a href="../arcs/seitei-war.html">Seitei War</a>.</p>""",
        """      <h2>Seitei War / Part 2</h2>
      <p>The present-tense hunt closed around chapter 115. The war book opens on Irishima: talks, Chiaki’s foresight, Datenseki, a kiln Kunishige has not yet looked at. Titled weeks now run through <a href="yagira-battle.html">Battle at Yagira Villa</a> (chapters 139–142). This list still does not recap those panels. Timeline: <a href="index.html">world</a>. Island: <a href="irishima.html">Irishima</a>. Villa: <a href="yagira-villa.html">Yagira</a>. Commute: <a href="../arcs/seitei-war.html">Seitei War</a>.</p>""",
    )

    ariu_card = '''      <a class="card" href="ariu.html"><div class="card-art p-ariu"><img loading="lazy" decoding="async" src="../assets/panels/ch113.png" alt="Ariu Mikaboshi"></div><div class="card-body"><span class="tag">Mikaboshi</span><h3>Ariu Mikaboshi</h3><p>Sumika. Insect constructs.</p></div></a>'''
    extra_cards = ariu_card + """
      <a class="card" href="shurin.html"><div class="card-art p-ariu"><img loading="lazy" decoding="async" src="../assets/panels/ch113.png" alt="Shurin Mikaboshi"></div><div class="card-body"><span class="tag">Mikaboshi</span><h3>Shurin Mikaboshi</h3><p>Albino prince. Ariu’s brother.</p></div></a>
      <a class="card" href="ra.html"><div class="card-art p-ariu"><img loading="lazy" decoding="async" src="../assets/panels/ch113.png" alt="Ra Mikaboshi"></div><div class="card-body"><span class="tag">Mikaboshi</span><h3>Ra Mikaboshi</h3><p>Tall guardian. Sumika.</p></div></a>
      <a class="card" href="zukon.html"><div class="card-art p-ariu"><img loading="lazy" decoding="async" src="../assets/panels/ch113.png" alt="Zukon Mikaboshi"></div><div class="card-body"><span class="tag">Mikaboshi</span><h3>Zukon Mikaboshi</h3><p>Diamond visor. Gleeful.</p></div></a>
      <a class="card" href="yukifu.html"><div class="card-art p-ariu"><img loading="lazy" decoding="async" src="../assets/panels/ch113.png" alt="Yukifu Mikaboshi"></div><div class="card-body"><span class="tag">Mikaboshi</span><h3>Yukifu Mikaboshi</h3><p>Loyal. Overconfident.</p></div></a>
      <a class="card" href="bansoro.html"><div class="card-art p-ariu"><img loading="lazy" decoding="async" src="../assets/panels/ch113.png" alt="Bansoro Mikaboshi"></div><div class="card-body"><span class="tag">Mikaboshi</span><h3>Bansoro Mikaboshi</h3><p>Rebreather. Black gas.</p></div></a>"""
    sub("characters/index.html", ariu_card, extra_cards)

    sub(
        "manga/index.html",
        "The chapter index on this site runs through 132, “Misaka” (27 September 2026).",
        "The chapter index on this site runs through 142, Battle at Yagira Villa, Part 4 (6 December 2026). Volume 13 is on the Jump comics calendar for 28 December 2026.",
    )
    sub(
        "manga/index.html",
        "VIZ Volume 8 is out; Volume 9 is listed for 3 November 2026.",
        "VIZ Volume 9 is out (3 November 2026); Volume 10 is listed for 2 February 2027.",
    )

    sub(
        "manga/publication.html",
        "The <a href=\"chapters.html\">chapter index</a> is the title list through 132, “Misaka.”",
        "The <a href=\"chapters.html\">chapter index</a> is the title list through 142, Battle at Yagira Villa, Part 4. Volume 13 is dated 28 December 2026 (ISBN 978-4-08-885319-2).",
    )
    sub(
        "manga/publication.html",
        "English Volume 8 is out; Volume 9 is listed for 3 November 2026; Volume 10 is listed for 2 February 2027 (ISBN 978-1-9747-6947-6).",
        "English Volume 9 is out (3 November 2026); Volume 10 is listed for 2 February 2027 (ISBN 978-1-9747-6947-6).",
    )

    # Part 2 closer paragraphs
    sub(
        "manga/part-2.html",
        '<p class="kicker">Ch. 116–133 · unfinished</p>',
        '<p class="kicker">Ch. 116–142 · unfinished</p>',
    )
    sub(
        "manga/part-2.html",
        "Chapter 133 is <a href=\"chapter-133.html\">a date</a>: Jump 2026 issue 45. File: <a href=\"../fun/september-2026-rest.html\">the September rest</a>. Official reading: <a href=\"https://www.viz.com/shonenjump/chapters/kagurabachi\">VIZ</a> and <a href=\"https://mangaplus.shueisha.co.jp/titles/100274\">MANGA Plus</a>. We do not host chapters.</p>",
        "Chapter 133 is <a href=\"chapter-133.html\">Misaka Version II</a> (巳坂二号). The war book then prints Masters of the Sword, The War Begins, Mikaboshi, Fork, Heavy Charge, and four Yagira Villa weeks through <a href=\"chapter-142.html\">chapter 142</a>. Chapter 143 is <a href=\"chapter-143.html\">a door</a> after the official December skip. File: <a href=\"../fun/september-2026-rest.html\">the September rest</a>, <a href=\"../fun/december-2026-rest.html\">the December rest</a>. Official reading: <a href=\"https://www.viz.com/shonenjump/chapters/kagurabachi\">VIZ</a> and <a href=\"https://mangaplus.shueisha.co.jp/titles/100274\">MANGA Plus</a>. We do not host chapters.</p>",
    )

    sub(
        "guide/where-to-buy.html",
        "If you want Japanese paper, twelve volumes are out; volume 13 is still a door.",
        "If you want Japanese paper, twelve volumes are out; volume 13 is dated 28 December 2026.",
    )
    sub(
        "collectibles/index.html",
        "Japanese volume 13 is still <a href=\"../manga/volume-13-door.html\">a door</a>.",
        "Japanese volume 13 is dated <a href=\"../manga/volume-13.html\">28 December 2026</a>.",
        required=False,
    )

    print("dec_patch done")


if __name__ == "__main__":
    main()
