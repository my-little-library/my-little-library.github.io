#!/usr/bin/env python3
"""소개 페이지를 만든다: python3 tools/build.py [--public]
소개 글은 이 파일, 처리방침과 약관과 도움말은 texts/, 모양은 tools/parts/ 에서 고친다.
맨 위의 html, style.css, site.js는 여기서 만들어지니 바로 고치지 않는다.
글에 빈칸([ ])이 남아 있으면 노랗게 칠하고 알려 준다. --public을 붙이면 빈칸이 있을 때 실패로 끝난다."""
import html, json, math, pathlib, re, shutil, sys

root = pathlib.Path(__file__).resolve().parent.parent
texts, parts, site = root / "texts", root / "tools" / "parts", root
(site / "en").mkdir(parents=True, exist_ok=True)

BASE = "https://my-little-library.github.io"
# 앱이 공개되면 https://apps.apple.com/app/id0000000000 꼴의 주소를 넣는다. 내려받기 자리가 모두 링크로 바뀐다.
APP_STORE = ""


def logo():
    """앱의 LogoShape.swift와 같은 획. 굵기가 바뀌는 한 줄을 테두리로 옮긴다."""
    curves = [[8, 370, 14, 200, 18, 60], [22, -8, 62, -6, 94, 42], [124, 88, 142, 140, 154, 200], [172, 130, 198, 66, 234, 24],
              [268, -12, 300, 4, 303, 54], [309, 190, 301, 330, 306, 446], [313, 544, 376, 546, 426, 466], [484, 372, 548, 230, 548, 104],
              [548, -26, 470, -28, 456, 84], [438, 226, 430, 336, 440, 446], [450, 548, 534, 548, 594, 466], [658, 372, 722, 230, 722, 104],
              [722, -26, 644, -28, 630, 84], [612, 226, 604, 336, 616, 446], [628, 550, 716, 556, 812, 466]]
    points, corners = [(0, 532)], []
    for c in curves:
        x, y = points[-1]
        for step in range(1, 25):
            t = step / 24; u = 1 - t
            points.append(tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * e + t**3 * f for a, b, e, f in ((x, c[0], c[2], c[4]), (y, c[1], c[3], c[5]))))
        corners.append(len(points) - 1)
    steps = [math.dist(a, b) for a, b in zip(points, points[1:])]
    total, length, width, radii = sum(steps), 0, 20, [11]
    for (a, b), step in zip(zip(points, points[1:]), steps):
        length += step
        width += (29 + (b[1] - a[1]) / max(step, .01) * 9 - width) * min(step * .018, 1)
        radii.append(width / 2 * (.5 + .5 * min((total - length) / 120, 1)))
    left, right = [], []
    for i, (x, y) in enumerate(points):
        (ax, ay), (bx, by) = points[max(i - 1, 0)], points[min(i + 1, len(points) - 1)]
        size = max(math.dist((ax, ay), (bx, by)), .01)
        nx, ny = -(by - ay) / size * radii[i], (bx - ax) / size * radii[i]
        left.append((x + nx, y + ny)); right.append((x - nx, y - ny))
    line = "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in left + right[::-1]) + "z"
    dots = "".join(f'<circle cx="{points[i][0]:.0f}" cy="{points[i][1]:.0f}" r="{radii[i]:.0f}"/>' for i in [0, corners[2], len(points) - 1])
    return line, dots


LINE, DOTS = logo()
LOGO = f'<svg viewBox="-20 -20 852 576" fill="currentColor" aria-hidden="true"><path d="{LINE}"/>{DOTS}</svg>'

TEXT = {
    "ko": dict(
        path="", root="", other_href="en/", other_lang="en", other_name="English",
        title="My Little Library · 읽은 책과 하루를 꽂아 두는 서재",
        description="읽은 책과 마음에 남은 구절, 오늘의 일기를 나만의 작은 도서관에 모아 보세요. 다 읽은 책은 책장에 꽂히고, 지난해의 오늘과 나란히 볼 수 있어요.",
        headline="읽은 책과 하루를<br>꽂아 두는 서재",
        lead="다 읽은 책을 책장에 꽂고, 마음에 남은 구절과 오늘의 일기를 함께 남기는 아이폰 앱이에요.",
        hello=dict(morning="좋은 아침이에요!", day="잠깐 숨 돌릴까요?", evening="저녁은 드셨나요?", night="오늘 하루도 애쓰셨어요"),
        library_note="오늘은 몇 쪽까지 읽었어요?", passage_note="오래 기억하고 싶은 한 줄", diary_note="오늘은 어떤 하루였나요?", badge_note="다음은 어떤 그림일까요?", shop_note="어디에 놓아 볼까요?", last_note="한 달에 한 권이어도 괜찮아요",
        soon="App Store에서 곧 만나요", get="App Store에서 받기",
        times_label="지금 방의 볕", morning="아침", day="한낮", evening="저녁", night="밤",
        home_alt="앱의 홈 화면. 볕이 드는 책상 위에 『하늘과 바람과 별과 시』가 놓여 있다",
        library_title="다 읽은 책은 책장에", library_text="바코드를 비추면 책을 찾아 줘요. 읽는 동안은 책상에 쌓이고, 마지막 쪽을 덮으면 그해의 책장에 꽂혀요.",
        library_alt="서재 화면. 읽는 책이 쌓여 있고 아래 책장에 다 읽은 책이 꽂혀 있다",
        passage_title="멈춰 선 문장도 함께", passage_text="책을 찍고 마음에 남은 줄만 골라 담아요. 나중에 그 책을 펼치면 담아 둔 구절이 기다리고 있어요.",
        film_alt="앱을 쓰는 모습. 책을 넘겨 보고 펼쳐 구절을 읽은 뒤 서재와 일기를 둘러본다", play="영상 재생", pause="영상 멈추기",
        diary_title="작년 오늘의 나", diary_text="말하거나 적어서 하루를 남겨요. 한 장을 펴면 지난해의 오늘이 나란히 보여요. 사진과 글을 마음대로 놓아 꾸밀 수도 있어요.",
        diary_alt="일기 화면. 12월 30일 아래에 2024년과 2025년의 일기가 이어진다",
        badge_title="기록이 뱃지가 돼요", badge_text="첫 책, 첫 구절, 다시 켠 등불. 읽고 남긴 만큼 천에 하나씩 수놓여요. 며칠을 쉬어도 줄지 않아요.",
        badge_alt="뱃지 화면. 덩굴 창과 물뿌리개, 새싹 같은 자수 뱃지가 천에 꿰매져 있다",
        shop_title="뱃지마다 작은 물건 하나", shop_text="뱃지를 얻으면 스티커와 종이, 책갈피와 선반 소품이 함께 와요. 일기와 책 표지를 꾸미고 서재에 놓아요.",
        shop_alt="문구점 화면. 도토리, 귤, 고슴도치 같은 스티커와 종이가 놓여 있다",
        last_title="한 권부터 꽂아 볼까요?", requires="iPhone, iOS 17 이상. 한국어와 영어.",
        privacy="개인정보 처리방침", terms="이용약관", support="도움말과 문의"),
    "en": dict(
        path="en/", root="../", other_href="../", other_lang="ko", other_name="한국어",
        title="My Little Library · Your books and days, kept",
        description="Keep the books you read, the lines you loved and a few words about today. Finished books join your shelf, and each day opens beside the same day in past years.",
        headline="Your books<br>and days, kept",
        lead="An iPhone app that shelves the books you finish, and keeps the lines you loved with a few words about today.",
        hello=dict(morning="Good morning!", day="Shall we take a breather?", evening="Have you had dinner?", night="You did well today"),
        library_note="How far did you get today?", passage_note="A line worth keeping", diary_note="How was your day?", badge_note="What will be stitched next?", shop_note="Where will you put it?", last_note="One book a month is plenty",
        soon="Coming soon to the App Store", get="Get it on the App Store",
        times_label="Light in the room", morning="Morning", day="Midday", evening="Evening", night="Night",
        home_alt="The Home screen, with a copy of Walden on a sunlit desk",
        library_title="Finished books go on the shelf", library_text="Scan a barcode to find a book. It stays on the desk while you read, and joins that year’s shelf when you close the last page.",
        library_alt="The Library screen, with a stack of current books above a shelf of finished ones",
        passage_title="Keep the line that stopped you", passage_text="Photograph a page and choose only the lines you want. They will be waiting the next time you open the book.",
        film_alt="Using the app: browsing books, opening one to read a passage, then visiting the library and diary", play="Play video", pause="Pause video",
        diary_title="You, a year ago today", diary_text="Speak or write a few words. Each page shows what you wrote on this day in past years. Arrange photos and words freely if you like.",
        diary_alt="The Diary screen, with entries from 2024 and 2025 under December 30",
        badge_title="Your reading, stitched", badge_text="A first book, a first passage, a lamp lit again. Each one is sewn onto the cloth as you read and write, and a few days off never takes one away.",
        badge_alt="The Badges screen, with embroidered badges of a vine window, a watering can and a sprout sewn onto cloth",
        shop_title="A small gift with every badge", shop_text="Badges bring stickers, paper, bookmarks and shelf pieces. Use them in your diary, on book covers and around your library.",
        shop_alt="The Stationery screen, with stickers of acorns, oranges and hedgehogs",
        last_title="Start with one book", requires="iPhone, iOS 17 or later. English and Korean.",
        privacy="Privacy Policy", terms="Terms of Use", support="Help & Support"),
}


HAND = json.loads((parts / "hand.json").read_text())


def hand(words, extra=""):
    """앱의 안부와 같은 손글씨 한 줄. 새 문장은 tools/hand.swift로 먼저 옮긴다."""
    line = HAND[words]
    return f'<svg class="hand{extra}" viewBox="0 0 {line["width"]} {line["height"]}" style="--long:{line["width"] / 100}" role="img" aria-label="{html.escape(words)}"><path d="{line["path"]}"/></svg>'


def fill(template, values):
    return re.sub(r"\{(\w+)\}", lambda found: values[found[1]], template)


for lang, text in TEXT.items():
    download = f'<a class="get" href="{APP_STORE}">{text["get"]}</a>' if APP_STORE else f'<span class="get">{text["soon"]}</span>'
    number = re.search(r"id(\d+)", APP_STORE)
    banner = f'<meta name="apple-itunes-app" content="app-id={number[1]}">\n' if number else ""
    notes = {key: hand(value) for key, value in text.items() if key.endswith("_note")}
    notes["hello"] = "".join(hand(words, f" {time}") for time, words in text["hello"].items())
    page = fill((parts / "index.html").read_text(), text | notes | dict(lang=lang, base=BASE, logo=LOGO, download=download, banner=banner))
    (site / text["path"] / "index.html").write_text(page)

shutil.copy(parts / "site.js", site)
(site / "style.css").write_text((parts / "style.css").read_text() + (parts / "paper.css").read_text())
(site / "media").mkdir(exist_ok=True)
(site / "media" / "logo.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -158 852 852"><style>g{{fill:#1e252c}}@media(prefers-color-scheme:dark){{g{{fill:#f3e8d6}}}}</style><g><path d="{LINE}"/>{DOTS}</g></svg>')
(site / ".nojekyll").write_text("")
(site / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
pages = ["", "en/", "privacy.html", "terms.html", "support.html"]
(site / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}/{page}</loc></url>" for page in pages) + "</urlset>\n")


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]", r"<mark>[\1]</mark>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]*\w", lambda mail: f'<a href="mailto:{mail[0]}">{mail[0]}</a>', text)
    return text.replace("`", "")


def section(body, lang):
    blocks, out = [b.strip() for b in body.strip().split("\n\n") if b.strip()], []
    for index, block in enumerate(blocks):
        lines = block.split("\n")
        if index == 0:
            out.append(f"<h1>{inline(lines[0].strip('*'))}</h1>")
            lines = lines[1:]
        text = [line for line in lines if not line.startswith("- ")]
        if text:
            out.append("<p>" + "<br>".join(map(inline, text)) + "</p>")
        items = [line[2:] for line in lines if line.startswith("- ")]
        if items:
            out.append("<ul>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ul>")
    return f'<section lang="{lang}" id="{lang}">' + "\n".join(out) + "</section>"


def paper(name, title, body):
    (site / f"{name}.html").write_text(f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | My Little Library</title>
<link rel="icon" href="/media/logo.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"></head>
<body class="paper"><header><a class="logo" href="/" aria-label="My Little Library">{LOGO}</a></header>
<main>{body}</main></body></html>
""")


unfilled = False
for source, name, title in [("PRIVACY", "privacy", "개인정보 처리방침 · Privacy Policy"), ("TERMS", "terms", "이용약관 · Terms of Use"), ("SUPPORT", "support", "도움말과 문의 · Support")]:
    _, korean, english = re.split(r"^## (?:한국어|English)$", (texts / f"{source}.md").read_text(), flags=re.M)
    paper(name, title, '<nav><a href="#ko">한국어</a><a href="#en">English</a></nav>\n' + section(korean, "ko") + "\n" + section(english, "en"))
    blanks = sorted(set(re.findall(r"\[[^\]]+\]", korean + english)))
    unfilled |= bool(blanks)
    print(f"{name}.html", "남은 빈칸: " + ", ".join(blanks) if blanks else "빈칸 없음")
paper("404", "찾는 페이지가 없어요", '<h1>찾는 페이지가 없어요</h1><p>주소가 바뀌었거나 없는 페이지예요.<br><span lang="en">This page could not be found.</span></p><p><a href="/">처음으로 · Home</a></p>')
print("index.html, en/index.html", "내려받기 주소: " + (APP_STORE or "아직 없음(자리만)"))
if unfilled and "--public" in sys.argv:
    sys.exit("빈칸이 남아 있어 아직 공개할 수 없습니다. texts/ 의 [ ]를 채워 주세요.")
