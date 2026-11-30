#!/usr/bin/env python3
"""Draw the news-image-20261129 entry: one 1024x1024 newspaper front page
summing up Sunday 29 November 2026.

Every story below was reported on 29 November 2026 (wire and news-site
reports read on 30 November 2026). The picture is drawn with PIL only,
deterministically: same code, same bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 240)
INK = (24, 26, 34)
ACCENT = (163, 32, 40)
MUTED = (96, 100, 112)
RULE = (24, 26, 34)
TAG_BG = (24, 26, 34)
TAG_FG = (250, 247, 240)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


LEADS = [
    ("SPAIN SWINGS RIGHT: PP + VOX WIN MAJORITY",
     "People's Party 134 seats, Vox 52, Socialists 116; Sanchez concedes after 8 years; turnout 79.5%, highest since 1982."),
    ("DRONE WAR: MOSCOW CLAIMS 1,017 DOWNED",
     "Second straight night over 1,000 claimed; Kyiv says Russia launched 140 drones; strikes kill at least 5 in Ukraine."),
    ("HOUTHIS CLAIM JEDDAH HIT; PAKISTAN DEPLOYS TO SAUDI",
     "Houthis claim 5 strikes incl. Jeddah port, unverified; coalition says it hit Ras Isa; Pakistan sends troops under Mecca pact."),
    ("ISRAEL UNITY TALKS END WITHOUT DEAL",
     "Netanyahu and Eisenkot meet 2 hours in Tel Aviv; no further talks expected; Netanyahu had offered to serve second."),
]

BRIEFS = [
    ("SWITZERLAND", "Voters back easing arms exports 54.3% to 36 partners; ban loud fireworks."),
    ("GREECE", "1,700 rescued or reach Crete in 48h, 'most difficult' of year; 2 dead off Gavdos."),
    ("UK", "DWP confirms cyberattack; benefit portals still offline; payments continue."),
    ("FRANCE", "Exhumes ex-minister Robert Boulin (d.1979) for autopsy in cold case."),
    ("EUROSTAR", "Widespread cancellations after Lille-Brussels incident; Paris-London hit."),
    ("OPEC+", "Defers 2027 output decision to 6 June 2027; targets unchanged for now."),
    ("ISRAEL", "Military to seek death penalty for Palestinian in first case under new law."),
    ("AFGHANISTAN", "Updated toll: school blast kills 10, wounds 110, mostly children."),
    ("PHILIPPINES", "Searches for about 30 citizens allegedly tricked into Russian army."),
    ("JAPAN", "Mulling 5-year defence spend just under 60 trillion yen; US unhappy."),
    ("JAPAN", "A-bomb survivors head to US for nuclear ban treaty review meeting."),
    ("TAIWAN", "Ruling DPP gains in local votes, wins 9+ seats but fails to take Taipei."),
    ("INDIA", "Opposition leaders meet Stalin in Chennai over delimitation bill."),
    ("INDIA", "13 killed as SUV rams heavy vehicle in Jharkhand's Ramgarh."),
    ("USA TECH", "Nvidia CEO Jensen Huang to face Congress over China chips this week."),
    ("TECH", "SpaceX denies report Iran used Starlink vs US forces: 'patently false'."),
    ("USA", "Black Friday online sales hit record $13.1bn, up 11%; store traffic falls."),
    ("MUSIC", "Beach Boys co-founder Mike Love dies at 85."),
    ("SUDAN", "Displaced groups warn hunger wider than UN famine-risk zones."),
    ("FALKLANDS", "Tribunal rejects Argentina bid to halt Sea Lion oil drilling, 18-3."),
    ("UN", "Rapporteur Albanese arrives in Mexico after Costa Rica barred entry."),
    ("ICC", "Assembly unity tested after US sanctions; meeting starts Monday."),
    ("HEALTH", "South Koreans flock to Japan to buy Mounjaro as import ban eases."),
    ("UKRAINE", "Russia claims capture of Kolomiytsi village in Dnipropetrovsk region."),
    ("F1", "Antonelli wins Qatar GP by 31.5s; Mercedes 1-2, Piastri third."),
    ("TENNIS", "Italy beat Spain 2-1 for 4th straight Davis Cup; Musetti stars."),
    ("FOOTBALL", "Arsenal 2-2 Man City; Arsenal stay 6 points clear at top."),
    ("FOOTBALL", "Everton 1-1 Liverpool in 249th Merseyside derby."),
    ("FOOTBALL", "Bournemouth 11th straight win; Spurs beat 10-man Sunderland 2-0."),
    ("NBA", "Wembanyama 40 pts as Spurs rout Celtics 126-105."),
    ("NBA", "Hawks rout Knicks 132-108; Lakers beat Grizzlies 103-95."),
    ("NFL", "Patriots rout Chargers 35-10; Texans edge Ravens 26-23 in OT."),
    ("NFL", "49ers rally past Seahawks 20-17; Giants beat Colts 34-30."),
    ("CRICKET", "New Zealand extend lead to 243 vs India on day 3 of 2nd Test."),
    ("HOCKEY", "India beat China 3-1 for 4th Women's Asian Champions Trophy."),
    ("FOOTBALL", "Japan women draw Brazil 2-2; Miyazawa scores brace."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26

    # Masthead
    d.rectangle([M, M, W - M, M + 6], fill=ACCENT)
    d.text((W / 2, M + 14), "THE DAY IN BRIEF", font=font(SERIF_B, 50), fill=INK, anchor="ma")
    d.text((W / 2, M + 76), "SUNDAY · 29 NOVEMBER 2026", font=font(SANS_B, 28), fill=ACCENT, anchor="ma")
    d.text((W / 2, M + 112), "One day of world news, as reported that day", font=font(SANS, 16), fill=MUTED, anchor="ma")
    y = M + 140
    d.line([M, y, W - M, y], fill=RULE, width=3)
    y += 12

    # Lead stories, two columns
    col_w = (W - 2 * M - 24) // 2
    lead_h_f = font(SERIF_B, 23)
    lead_b_f = font(SANS, 17)
    col_y = [y, y]
    for i, (head, deck) in enumerate(LEADS):
        c = i % 2
        x = M + c * (col_w + 24)
        cy = col_y[c]
        for line in wrap(d, head, lead_h_f, col_w):
            d.text((x, cy), line, font=lead_h_f, fill=INK)
            cy += 27
        for line in wrap(d, deck, lead_b_f, col_w):
            d.text((x, cy), line, font=lead_b_f, fill=(52, 56, 68))
            cy += 21
        col_y[c] = cy + 10
    y = max(col_y) + 2
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 10

    # Briefs in four columns with region tags
    tag_f = font(SANS_B, 10.5)
    brief_f = font(SANS, 13)
    bcol_w = (W - 2 * M - 3 * 16) // 4
    # Greedy balance: each brief goes to the currently shortest column,
    # estimated by wrapped line count.
    cols = [[], [], [], []]
    heights = [0, 0, 0, 0]
    for tag, text in BRIEFS:
        tw = d.textlength(tag, font=tag_f) + 9
        est = 16 + 15 * max(0, len(wrap(d, text, brief_f, bcol_w - tw - 6)) - 1) + 4
        c = heights.index(min(heights))
        cols[c].append((tag, text))
        heights[c] += est
    bottoms = []
    for c in range(4):
        x = M + c * (bcol_w + 16)
        cy = y
        for tag, text in cols[c]:
            tw = d.textlength(tag, font=tag_f) + 9
            d.rounded_rectangle([x, cy, x + tw, cy + 15], radius=3, fill=TAG_BG)
            d.text((x + 4.5, cy + 2), tag, font=tag_f, fill=TAG_FG)
            lines = wrap(d, text, brief_f, bcol_w - tw - 6)
            if lines:
                d.text((x + tw + 6, cy + 1), lines[0], font=brief_f, fill=INK)
            cy += 16
            for line in lines[1:]:
                d.text((x, cy), line, font=brief_f, fill=INK)
                cy += 15
            cy += 3
        bottoms.append(cy)

    # Footer
    fy = H - M - 36
    d.line([M, fy, W - M, fy], fill=RULE, width=2)
    foot_f = font(SANS, 14)
    d.text((W / 2, fy + 8), "Reports of Sunday 29 November 2026 · wire and news-site reporting read 30 November 2026",
           font=foot_f, fill=MUTED, anchor="ma")
    d.text((W / 2, fy + 27), "Spain swings right, a drone war over Ukraine, Red Sea ports under fire, Israel talks stall.",
           font=foot_f, fill=MUTED, anchor="ma")

    print("briefs bottoms:", bottoms, "footer at", fy)
    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
