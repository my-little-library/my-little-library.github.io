// 시각 고르기와 소개 영상. 방문자를 세거나 무엇을 저장하지 않는다.
const root = document.documentElement;
const wall = document.querySelector("meta[name=theme-color]");

function shine(time) {
  root.dataset.time = time;
  wall.content = getComputedStyle(root).getPropertyValue("--wall").trim();
}
for (const input of document.querySelectorAll("input[name=time]")) {
  input.checked = input.value === root.dataset.time;
  input.addEventListener("change", () => shine(input.value));
}
shine(root.dataset.time);

const film = document.querySelector(".film");
const video = film.querySelector("video");
const button = film.querySelector("button");
let chosen = false; // 직접 멈추거나 튼 뒤에는 저절로 바꾸지 않는다

for (const event of ["play", "pause"]) {
  video.addEventListener(event, () => {
    film.classList.toggle("playing", !video.paused);
    button.setAttribute("aria-label", video.paused ? button.dataset.play : button.dataset.pause);
  });
}
button.addEventListener("click", () => {
  chosen = true;
  if (video.paused) video.play().catch(() => {}); else video.pause();
});
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  new IntersectionObserver(([entry]) => {
    if (chosen) return;
    if (entry.isIntersecting) video.play().catch(() => {}); else video.pause();
  }, { threshold: 0.4 }).observe(video);
}
