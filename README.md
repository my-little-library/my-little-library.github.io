<p align="center">
  <img src="media/icon-180.png" width="96" alt="나의 작은 도서관 로고">
</p>

<h1 align="center">나의 작은 도서관</h1>

<p align="center"><b>한국어</b> · <a href="README.en.md">English</a></p>

<p align="center">
  <b>읽은 책과 하루를 꽂아 두는 서재</b><br>
  창으로 볕이 드는 방에 책이 한 권씩 쌓이는 아이폰 앱
</p>

<p align="center">
  <a href="https://my-little-library.github.io">소개 페이지</a> ·
  <a href="https://my-little-library.github.io/support.html">도움말</a> ·
  <a href="https://my-little-library.github.io/privacy.html">개인정보 처리방침</a> ·
  <a href="https://my-little-library.github.io/terms.html">이용약관</a>
</p>

<p align="center">
  <img src="media/film-ko.gif" width="280" alt="앱을 쓰는 모습. 책을 넘겨 보고 펼쳐 구절을 읽은 뒤 서재와 일기, 내 자리를 둘러본다">
</p>

> **곧 App Store에서 만나요.** 지금은 출시를 준비하고 있어요.

---

## 이런 앱이에요

읽은 책과 마음에 남은 구절, 오늘의 일기를 한곳에 모아 둬요.
며칠 쉬어도 탓하지 않아요. 다시 열면 읽던 책이 그 자리에 놓여 있어요.

| | | |
|:---:|:---:|:---:|
| <img src="media/library-ko.webp" width="220" alt="서재 화면"> | <img src="media/diary-ko.webp" width="220" alt="일기 화면"> | <img src="media/stationery-ko.webp" width="220" alt="문구점 화면"> |
| **서재** | **일기** | **문구점** |
| 바코드를 비추면 책을 찾아 주고, 다 읽으면 그해의 책장에 꽂혀요. | 말하거나 적어서 남기고, 지난해의 오늘과 나란히 봐요. | 뱃지를 얻으면 스티커와 종이, 소품이 함께 와요. |

### 이런 것도 있어요

- **구절**: 책을 찍고 마음에 남은 줄만 골라 담아요.
- **하루의 볕**: 아침과 낮, 해 질 녘과 밤에 따라 방의 빛이 달라져요.
- **꾸미는 표지와 일기**: 사진과 스티커, 글씨를 놓아 나만의 책으로 만들어요.
- **창밖의 날씨**: 도시를 고르면 그곳의 비와 눈이 창에 비쳐요.
- **뱃지**: 읽고 남긴 만큼 천에 하나씩 꿰매져요. 며칠을 쉬어도 줄지 않아요.
- **잠금과 백업**: Face ID나 앱 비밀번호로 잠그고, 고른 폴더에 스스로 백업해 둬요.
- **한국어 · 영어**: 아이폰의 언어 설정을 따라가요.

<p align="center">
  <img src="media/home-morning-ko.webp" width="180" alt="아침의 홈 화면">
  <img src="media/home-day-ko.webp" width="180" alt="낮의 홈 화면">
  <img src="media/home-evening-ko.webp" width="180" alt="해 질 녘의 홈 화면">
  <img src="media/home-night-ko.webp" width="180" alt="밤의 홈 화면">
</p>

---

<details>
<summary><b>이 저장소에 대해</b> (소개 페이지 소스)</summary>

<br>

소개 페이지와 도움말, 개인정보 처리방침, 이용약관이 들어 있어요. 앱의 코드는 없어요.

- 정적 HTML · CSS만 써요. 영어판 소개는 `en/` 아래에 있어요.
- 내 컴퓨터에서 보기: `python3 -m http.server 8765` 뒤 `http://localhost:8765`
- 고치는 곳: 소개 글은 `tools/build.py`, 모양은 `tools/parts/`, 처리방침 · 약관 · 도움말은 `texts/`
- 손글씨 한 줄은 `tools/hand.swift`로 그림(SVG)으로 옮겨 `tools/parts/hand.json`에 둬요. 글꼴은 나눔손글씨 펜(SIL Open Font License 1.1)이에요.
- 고친 뒤 만들기: `python3 tools/build.py`. 맨 위의 HTML과 CSS는 여기서 만들어지니 바로 고치지 않아요.

</details>

## 저작권

© 2027 My Little Library. 글과 그림을 포함한 이 저장소의 내용은 따로 허락 없이 가져다 쓸 수 없어요.
