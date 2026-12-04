"""Original generator for 'The World', Thursday 3 December 2026.

Draws a dense broadsheet-style newspaper page with Pillow from the
story list below (headlines and decks written in this session from
web research into the day's reporting). No network, no randomness,
no external images: every shape and letter is drawn here. The type
sizes step down deterministically until the page fits. Output is a
deterministic 1024x1024 PNG written next to this script as entry.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
GREY = (80, 76, 68)
RULE = (168, 158, 138)
RED = (158, 27, 27)
NAVY = (24, 48, 82)
TEAL = (16, 92, 88)
GOLD = (172, 122, 20)
PANEL = (238, 233, 219)
BAR = (22, 22, 22)

FONT_DIR = Path("/usr/share/fonts/truetype/liberation")


def font(name, size):
    path = FONT_DIR / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    raise FileNotFoundError(f"missing font: {path}")


MASTHEAD = font("LiberationSerif-Bold.ttf", 56)
KICKER = font("LiberationSans-Bold.ttf", 10)
DATE_FONT = font("LiberationSans-Bold.ttf", 16)
LEAD_HEAD = font("LiberationSerif-Bold.ttf", 27)
LEAD_DECK = font("LiberationSerif-Regular.ttf", 13)
LEAD_KICK = font("LiberationSans-Bold.ttf", 11)
SECT = font("LiberationSans-Bold.ttf", 10)
FOOT = font("LiberationSans-Regular.ttf", 9)

MARGIN = 30
COL_GAP = 16
N_COLS = 4
COL_W = (W - 2 * MARGIN - (N_COLS - 1) * COL_GAP) // N_COLS

# (section, headline, deck) -- filled in from the day's reporting.
# The first item is the lead story.
STORIES = [
    ("UKRAINE", "Russian strike hits Kyiv shopping centre, at least four killed",
     "A Russian strike hit the roof of a shopping centre in Kyiv's Obolon district on the morning of 3 December, killing at least four people, Mayor Vitali Klitschko confirmed. The BBC reported the volume of drones and missiles had overwhelmed air defences."),
    ("MIDDLE EAST", "IRGC says tanker hit a mine leaving the Strait of Hormuz",
     "Iran's Revolutionary Guards said a tanker hit a sea mine leaving the strait by an unauthorised route. Uncorroborated."),
    ("MIDDLE EAST", "US-backed Gaza force to deploy 500 troops within 60 days",
     "Maj. Gen. Jasper Jeffers said the force would deploy to Israeli-controlled Gaza, initially Rafah, to disarm Hamas."),
    ("MIDDLE EAST", "Gaza flooding drowns boy; 20,000 tents flooded",
     "Heavy rain flooded over 20,000 tents and affected 4,902 families, Gaza's Winter Emergency Committee said."),
    ("MIDDLE EAST", "Syria's naval chief killed in Saudi Arabia; cause disputed",
     "Maj. Gen. Mohammed al-Saud and three officers died at a naval camp. Accident or Houthi strike: cause unresolved."),
    ("MIDDLE EAST", "Houthi missile towards Riyadh intercepted; four hurt",
     "Saudi air defences destroyed a Houthi cruise missile fired towards Riyadh, the coalition said; four people were hurt."),
    ("MIDDLE EAST", "Hezbollah supporters protest in Beirut for second night",
     "Reuters reported supporters protested for a second evening over a court case against 13 accused smugglers."),
    ("MIDDLE EAST", "Six Bennett allies break away to talk to Eisenkot",
     "All six Knesset members allied to Naftali Bennett said they would negotiate directly with PM-elect Gadi Eisenkot."),
    ("EUROPE", "Russia says it struck two cargo ships off Odesa",
     "Russia said its forces struck two vessels carrying weapons for Ukraine. Ukraine had not confirmed the claim."),
    ("EUROPE", "Ukraine says it struck Taneco refinery in Tatarstan",
     "Ukraine's General Staff said its forces struck the Taneco refinery in Nizhnekamsk, over 1,000 km from the front."),
    ("EUROPE", "Russian strike on Kharkiv injures nine",
     "A Russian strike injured nine people in Kharkiv, Mayor Ihor Terekhov confirmed on 3 Dec."),
    ("EUROPE", "Germany summons Russia's envoy over Kyiv embassy damage",
     "Germany summoned Russia's ambassador on 3 Dec after its Kyiv embassy was damaged in drone attacks on 2 Dec."),
    ("EUROPE", "Denmark to sign French nuclear-deterrence declaration",
     "PM Mette Frederiksen was to meet President Macron in Paris to sign a declaration on nuclear-deterrence cooperation."),
    ("EUROPE", "Britain to ban ransom payments for public sector",
     "Britain said it would ban hospitals, councils and critical-infrastructure operators from paying hacker ransoms."),
    ("EUROPE", "EU preliminarily finds Meta failed on scam ads",
     "The Commission preliminarily found Meta failed to protect users from scam ads. No fine yet; Meta rejected the findings."),
    ("EUROPE", "Russia summons envoys over fake Burnham-Macron call",
     "Russia summoned the UK and French ambassadors over a transcript both dismissed as fake; the Kremlin called it genuine."),
    ("EUROPE", "Nobel Peace Prize chair denied a second term",
     "Norway's Labour Party did not re-nominate Jorgen Watne Frydnes, the first chair in 125 years to leave unrenewed."),
    ("ASIA-PACIFIC", "Japan stays alert as China cites provocations for patrols",
     "Japan said it would stay alert after China flew combat-readiness patrols over the East China Sea; Japan scrambled jets."),
    ("ASIA-PACIFIC", "Kim ends first state visit to China with Tianjin tour",
     "Kim Jong Un toured Tianjin on 2-3 Dec before his state visit ended, China's foreign ministry said on 3 Dec."),
    ("ASIA-PACIFIC", "India's parliament passes delimitation package",
     "The Rajya Sabha passed the bills by 177 votes to 65, paving the way for up to 850 Lok Sabha seats, a third for women."),
    ("ASIA-PACIFIC", "China proposes rules to curb emotional bonds with robots",
     "The BBC reported on 3 Dec that China had proposed rules requiring robots to make clear they are machines."),
    ("ASIA-PACIFIC", "Japan and US finance chiefs to hold online talks",
     "Finance Minister Satsuki Katayama and Treasury Secretary Scott Bessent were to meet online as the dollar neared 161 yen."),
    ("ASIA-PACIFIC", "Nepal declares 3,915 missing from August floods dead",
     "Nepal declared 3,915 missing from August floods dead, lifting the toll to 5,366. Reports differed on the announcement day."),
    ("ASIA-PACIFIC", "Bougainville vows to press on after PNG vote",
     "President Ishmael Toroama vowed to keep pursuing independence despite PNG's 81-25 vote against ratifying the 2019 referendum."),
    ("ASIA-PACIFIC", "China's services activity expands faster in November",
     "The RatingDog services PMI hit 51.4 in November, above a 50.6 forecast, Reuters reported on 3 Dec."),
    ("AFRICA", "UAE quits Sudan peace Quad; Sudan welcomes move",
     "The UAE announced its immediate withdrawal from the US-led Quad on 2 Dec; Sudan's government welcomed it on 3 Dec."),
    ("AFRICA", "Senegal families mourn after migrant boat tragedy",
     "Families told the BBC of grief after a boat from Senegal ran aground off Mauritania; the death toll is unverified."),
    ("AFRICA", "Ethiopia backs move to presidential system",
     "Parliament approved changes moving to a presidential system in 2027; PM Abiy Ahmed is expected to become president in April."),
    ("AFRICA", "Botswana investigates deaths of more than 40 elephants",
     "At least 41 carcasses were found in the Central Kalahari after a water-pump failure, the BBC reported; post-mortems pending."),
    ("AFRICA", "Zimbabwe pledges fuel lifeline to Malawi",
     "Zimbabwe pledged 200,000 litres as a donation and 800,000 litres a day commercially after talks in Harare on 3 Dec."),
    ("AFRICA", "Ghana hosts former African leaders for dialogue",
     "President John Mahama hosted 13 former African leaders in Accra, ahead of leading the African Union in 2027."),
    ("AMERICAS", "Nvidia chief grilled in Senate over China chips",
     "Jensen Huang faced hostile Senate questioning over export controls, conceding computers with Nvidia chips were being smuggled."),
    ("AMERICAS", "Nvidia's top lawyer contradicted Huang, lawmakers say",
     "Lawmakers said general counsel Tim Teter contradicted Huang, answering in detail where Huang said he did not know."),
    ("AMERICAS", "Tech giants back urgent encryption upgrade",
     "Eight firms backed a US call to speed the move to post-quantum encryption after an NSA warning on AI and cryptography."),
    ("AMERICAS", "Trump signs 63 pardons and commutations",
     "President Donald Trump signed 63 pardons and commutations, including drug cases and nine Clean Air Act convictions."),
    ("AMERICAS", "Hasan execution cleared; Army reschedules to Saturday",
     "An appeals court cleared Nidal Hasan's firing-squad execution; the Army moved it to Saturday 5 Dec; lawyers appealed to the Supreme Court."),
    ("AMERICAS", "Bolivia's ex-army chief jailed 15 years over coup attempt",
     "Juan Jose Zuniga was sentenced to 15 years for leading the June 2024 coup attempt, per a ruling excerpt obtained by AFP."),
    ("BUSINESS, TECH & SPORT", "Markets end mixed as encryption warning lifts cyber shares",
     "The S&P 500 rose 0.1% and the Nasdaq 0.3% while the Dow eased 0.2%, Econoday reported; cybersecurity shares rose sharply."),
    ("BUSINESS, TECH & SPORT", "US services strengthen; jobless claims fall to 181,000",
     "The ISM services index rose to 55.8 in November, released on 3 Dec, and first-time jobless claims fell to 181,000."),
    ("BUSINESS, TECH & SPORT", "Tottenham held 1-1 by Fulham",
     "Rodrigo Muniz put Fulham ahead in the 21st minute; Lucas Bergvall equalised in the 60th at Tottenham Hotspur Stadium."),
    ("GLOBAL", "Europa Clipper flies by Earth on its way to Jupiter",
     "NASA's Europa Clipper passed about 3,200 km above Africa at 20:14 UTC on 3 Dec for a gravity assist towards Jupiter."),
    ("GLOBAL", "Space-station crew studies muscle, cancer and drug crystals",
     "Expedition 75 crew worked on medicine experiments from a Cygnus XL cargo craft, including muscle cells and drug crystals."),
    ("GLOBAL", "WMO: strongest El Nino on record to persist into 2027",
     "The World Meteorological Organization said on 3 Dec the 2026/27 El Nino is the strongest since modern records began in 1950."),
    ("GLOBAL", "November first month more than 2C above pre-industrial levels",
     "Copernicus data showed November averaged over 2.05C above pre-industrial levels, the first month past 2C."),
    ("GLOBAL", "Vatican report finds many nuns and friars abused by superiors",
     "The Vatican's child-protection commission reported clear evidence many nuns and friars suffered abuse by superiors."),
    ("GLOBAL", "US proposes first federal definition of ultra-processed food",
     "The Trump administration proposed a first draft research definition of ultra-processed food, reported by AP and NPR on 3 Dec."),
]


def section_color(name):
    return {
        "MIDDLE EAST": RED,
        "EUROPE": NAVY,
        "ASIA-PACIFIC": TEAL,
        "AFRICA": GOLD,
        "AMERICAS": (110, 52, 110),
        "GLOBAL": (0, 88, 88),
        "UNITED STATES": (40, 40, 40),
        "BUSINESS, TECH & SPORT": (60, 90, 40),
    }.get(name, INK)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, leading, fill=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story_h(draw, headline, deck, head_fnt, head_lead, deck_fnt, deck_lead):
    h = len(wrap(draw, headline, head_fnt, COL_W)) * head_lead
    h += len(wrap(draw, deck, deck_fnt, COL_W)) * deck_lead + 2
    return h + 6


def draw_globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=NAVY,
                 width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=NAVY, width=2)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 200, 340,
             fill=NAVY, width=2)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 20, 160,
             fill=NAVY, width=2)
    for dx, dy in [(-r // 3, -r // 4), (r // 4, r // 5), (0, -r // 2)]:
        draw.ellipse([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4],
                     fill=RED)


def layout_columns(draw, items, top, bottom, head_fnt, head_lead,
                   deck_fnt, deck_lead):
    """Split the body stories into contiguous column ranges, choosing the
    split points that minimise the tallest column. Returns (cols, fits).
    A section header (21px) is charged at the top of every column and at
    every section change inside a column, matching the draw phase."""
    n = len(items)
    heights = [story_h(draw, h, dk, head_fnt, head_lead, deck_fnt, deck_lead)
               for _, h, dk in items]
    # change[k] = 1 when story k starts a new section after story k-1.
    change = [0] * n
    for k in range(1, n):
        if items[k][0] != items[k - 1][0]:
            change[k] = 1
    pref_h = [0] * (n + 1)
    pref_c = [0] * (n + 1)
    for k in range(n):
        pref_h[k + 1] = pref_h[k] + heights[k]
        pref_c[k + 1] = pref_c[k] + change[k]

    def col_height(i, j):
        # Stories i..j-1 plus one header per section start in the range.
        headers = 1 + (pref_c[j] - pref_c[i + 1])
        return pref_h[j] - pref_h[i] + 21 * headers

    budget = bottom - top
    best = None
    # Brute-force the 3 split points; n is small. Minimise tallest column,
    # then total slack, so the choice is deterministic.
    for a in range(1, n - 2):
        for b in range(a + 1, n - 1):
            for c in range(b + 1, n):
                hs = (col_height(0, a), col_height(a, b),
                      col_height(b, c), col_height(c, n))
                key = (max(hs), sum(hs))
                if best is None or key < best[0]:
                    best = (key, (a, b, c), hs)
    _, (a, b, c), hs = best
    bounds = [0, a, b, c, n]
    cols = [items[bounds[i]:bounds[i + 1]] for i in range(N_COLS)]
    return cols, max(hs) <= budget


def main():
    if not STORIES:
        raise SystemExit("STORIES is empty: fill it from the day's reporting first")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Nameplate.
    d.text((MARGIN, 18), "ONE DAY IN THE WORLD", font=KICKER, fill=GREY)
    right_kick = "ONE IMAGE  ·  ALL THE NEWS"
    d.text((W - MARGIN, 18), right_kick, font=KICKER, fill=GREY, anchor="ra")
    d.text((W // 2, 30), "The World", font=MASTHEAD, fill=INK, anchor="ma")
    d.rectangle([MARGIN, 104, W - MARGIN, 130], fill=BAR)
    d.text((W // 2, 110), "THURSDAY  3  DECEMBER  2026", font=DATE_FONT,
           fill=PAPER, anchor="ma")

    # Lead story: headline + deck left, globe panel right.
    lead_section, lead_head, lead_deck = STORIES[0]
    lead_w = W - 2 * MARGIN - 230
    d.text((MARGIN, 148), lead_section, font=LEAD_KICK, fill=RED)
    y = draw_wrapped(d, MARGIN, 164, lead_head, LEAD_HEAD, lead_w, 31)
    y = draw_wrapped(d, MARGIN, y + 5, lead_deck, LEAD_DECK, lead_w, 17)
    panel_x = W - MARGIN - 204
    d.rectangle([panel_x, 146, W - MARGIN, 146 + 100], fill=PANEL,
                outline=RULE, width=1)
    d.text((panel_x + 10, 154), "THE DAY IN ONE PAGE", font=KICKER,
           fill=GREY)
    draw_globe(d, panel_x + 102, 146 + 62, 32)
    lead_bottom = max(y, 146 + 100) + 10
    d.line([MARGIN, lead_bottom, W - MARGIN, lead_bottom], fill=INK, width=2)

    body_top = lead_bottom + 10
    foot_y = H - 26
    bottom = foot_y - 12

    # Step the body type down until the page fits. Deterministic.
    for head_size, head_lead, deck_size, deck_lead in [
            (13, 16, 10, 13), (12, 15, 9, 12), (12, 14, 9, 11),
            (11, 13, 9, 11)]:
        head_fnt = font("LiberationSerif-Bold.ttf", head_size)
        deck_fnt = font("LiberationSans-Regular.ttf", deck_size)
        cols, fits = layout_columns(d, STORIES[1:], body_top, bottom,
                                    head_fnt, head_lead, deck_fnt, deck_lead)
        if fits:
            break

    for ci in range(N_COLS):
        x = MARGIN + ci * (COL_W + COL_GAP)
        y = body_top
        cur_section = None
        for section, headline, deck in cols[ci]:
            if section != cur_section:
                col = section_color(section)
                d.rectangle([x, y + 1, x + 7, y + 10], fill=col)
                d.text((x + 11, y), section, font=SECT, fill=INK)
                d.line([x, y + 14, x + COL_W, y + 14], fill=RULE, width=1)
                y += 21
                cur_section = section
            y = draw_wrapped(d, x, y, headline, head_fnt, COL_W, head_lead)
            y = draw_wrapped(d, x, y + 2, deck, deck_fnt, COL_W, deck_lead,
                             fill=GREY)
            y += 4

    d.line([MARGIN, foot_y - 6, W - MARGIN, foot_y - 6], fill=RULE, width=1)
    d.text((MARGIN, foot_y), "Headlines and decks written from the day's "
           "reporting. Sources in stories.md.", font=FOOT, fill=GREY)
    n = len(STORIES)
    d.text((W - MARGIN, foot_y), f"{n} stories",
           font=FOOT, fill=GREY, anchor="ra")

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)


if __name__ == "__main__":
    main()
