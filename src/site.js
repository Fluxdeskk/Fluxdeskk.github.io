// Everything here is an extra. The pages read the same without it.
const root = document.documentElement;
document.getElementById("theme").addEventListener("click", () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  try { localStorage.theme = root.dataset.theme; } catch {}
});
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", event => {
  try { if (localStorage.theme) return; } catch {}
  root.dataset.theme = event.matches ? "dark" : "light";
});

// The window in the first picture can be moved over the scene.
const scene = document.querySelector(".scene"), view = scene?.querySelector(".view");
view?.addEventListener("pointerdown", event => {
  if (event.button || (event.pointerType === "touch" && !event.target.closest(".bar"))) return;
  event.preventDefault();
  view.setPointerCapture(event.pointerId);
  const area = scene.getBoundingClientRect(), box = view.getBoundingClientRect(), bar = view.firstElementChild.offsetHeight;
  const from = { x: box.left - area.left - event.clientX, y: box.top - area.top + bar - event.clientY };
  const edge = innerWidth - area.left;
  // Keep clear of the headline where the two sit side by side.
  const copy = document.querySelector(".hero-copy").getBoundingClientRect();
  const start = copy.bottom > area.top && copy.right < innerWidth * .7 ? Math.max(copy.right - area.left, 0) + 8 : 8;
  const move = now => {
    const x = Math.min(Math.max(from.x + now.clientX, start), Math.min(area.width, edge) - box.width - 8);
    const y = Math.min(Math.max(from.y + now.clientY, bar + 8), area.height - box.height + bar - 8);
    scene.style.animation = "none";
    scene.style.setProperty("--x", `${100 * x / area.width}%`);
    scene.style.setProperty("--y", `${100 * y / area.height}%`);
  };
  view.addEventListener("pointermove", move);
  view.addEventListener("lostpointercapture", () => view.removeEventListener("pointermove", move), { once: true });
});

for (const input of document.querySelectorAll(".compare input"))
  input.addEventListener("input", () => input.parentElement.style.setProperty("--cut", `${input.value}%`));

for (const button of document.querySelectorAll(".command button"))
  button.addEventListener("click", async () => {
    await navigator.clipboard.writeText(button.parentElement.querySelector("code").textContent);
    button.setAttribute("aria-label", "Copied");
    button.firstElementChild.firstElementChild.setAttribute("href", button.dataset.done);
    setTimeout(() => { button.setAttribute("aria-label", "Copy"); button.firstElementChild.firstElementChild.setAttribute("href", button.dataset.copy); }, 1600);
  });
