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

// Which package fits this computer? Browsers say little about the processor.
// Chromium tells when asked. Safari calls every Mac an Intel one, and only the
// graphics give it away: the texture formats of phones exist on Apple's own chips.
const mac = () => {
  try {
    const gl = document.createElement("canvas").getContext("webgl"), more = gl.getExtension("WEBGL_debug_renderer_info");
    const name = String(gl.getParameter(more ? more.UNMASKED_RENDERER_WEBGL : gl.RENDERER));
    if (/Apple M\d/.test(name)) return "arm64";
    if (/Intel|AMD|Radeon|NVIDIA|GeForce/i.test(name)) return "x64";
    if (/Apple/.test(name)) return gl.getSupportedExtensions().some(one => /_(astc|etc)$/.test(one)) ? "arm64" : "x64";
  } catch {}
};
const computer = async () => {
  const agent = navigator.userAgent, told = navigator.userAgentData;
  if (/Android|iPhone|iPad|iPod|CrOS|Mobile/.test(agent) || told?.mobile || (/Macintosh/.test(agent) && navigator.maxTouchPoints > 1)) return {};
  const system = /Windows NT/.test(agent) ? "windows" : /Macintosh/.test(agent) ? "macos" : /Linux|X11/.test(agent) ? "linux" : undefined;
  if (!system || /Windows NT [1-6]\.|i[3-6]86/.test(agent)) return { old: !!system };
  let chip;
  try {
    const { architecture } = await told.getHighEntropyValues(["architecture"]);
    chip = { arm: "arm64", x86: "x64" }[architecture];
  } catch {}
  if (!chip) chip = system === "macos" ? mac() : /aarch64|arm64/i.test(agent) ? "arm64" : "x64";
  return { system, chip };
};
const systems = { windows: "Windows", macos: "macOS", linux: "Linux" };
const chips = { windows: { x64: "Intel or AMD processor", arm64: "ARM processor" }, macos: { arm64: "Apple silicon", x64: "Intel processor" }, linux: { x64: "Intel or AMD processor", arm64: "ARM processor" } };

const starts = document.querySelectorAll("[data-get]");
if (starts.length) computer().then(({ system, chip }) => {
  if (system && chip) for (const button of starts) {
    button.lastElementChild.textContent = `Download for ${systems[system]}`;
    button.hash = "start";
  }
});

const panel = document.getElementById("get");
if (panel) {
  const data = JSON.parse(document.getElementById("packages").textContent);
  const at = id => document.getElementById(id), size = key => data.packages[key].bytes ? `${Math.round(data.packages[key].bytes / 1e6)} MB` : "follows shortly";
  const file = key => `${data.files}${data.version}/${data.packages[key].name}`;
  const link = (key, text, style) => {
    const one = document.createElement("a");
    if (data.packages[key].bytes) one.href = file(key);
    one.textContent = text; one.dataset.package = key;
    if (style) one.className = style;
    return one;
  };
  let late; // Shows the panel again, if the answer comes after it.
  // A release that came out after this page was built, or the same one published again with
  // other files. Only one with every package counts.
  const newest = async () => {
    const reply = await fetch(data.api, { headers: { Accept: "application/vnd.github+json" }, signal: AbortSignal.timeout(4000) });
    if (reply.status === 404) {
      // There is no release at the moment, so the links of this page lead nowhere.
      data.gone = true;
      for (const one of document.querySelectorAll("[data-package]")) one.removeAttribute("href");
      return late?.();
    }
    if (!reply.ok) return;
    const release = await reply.json(), version = /^v(\d+\.\d+\.\d+)$/.exec(release.tag_name)?.[1];
    const order = (a, b) => a.split(".").map((part, n) => part - b.split(".")[n]).find(Boolean) ?? 0;
    if (!version || order(version, data.version) < 0) return;
    const packages = {};
    for (const [key, names] of Object.entries(data.names)) {
      const asset = names.map(name => release.assets.find(one => one.name === name.replace("{version}", version))).find(Boolean);
      const sum = /^sha256:([0-9a-f]{64})$/.exec(asset?.digest)?.[1];
      if (!sum) return;
      packages[key] = { name: asset.name, bytes: asset.size, sha256: sum };
    }
    Object.assign(data, { version, packages, date: release.published_at.slice(0, 10) });
    const each = (name, change) => document.querySelectorAll(`[data-${name}]`).forEach(change);
    each("package", one => { one.href = file(one.dataset.package); });
    each("size", one => { one.textContent = size(one.dataset.size); });
    each("name", one => { one.textContent = packages[one.dataset.name].name; });
    each("sum", one => { one.textContent = packages[one.dataset.sum].sha256; });
    each("version", one => { one.textContent = version; });
    late?.();
    each("date", one => { one.textContent = new Date(data.date).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }); });
  };
  const show = ({ system, chip, old }) => {
    panel.hidden = false;
    if (!system) {
      at("get-tag").textContent = "For your computer";
      at("get-title").textContent = old ? "FluxDesk needs a newer system" : "Open this page on a computer";
      at("get-facts").textContent = `FluxDesk runs on 64-bit Windows 10 and 11, macOS 13 or newer, and Linux.${old ? "" : " There is no app for phones and tablets yet."}`;
      return;
    }
    if (data.gone) {
      at("get-title").textContent = "The next release is on its way";
      at("get-buttons").replaceChildren(); at("get-more").replaceChildren(); at("get-status").textContent = "";
      at("get-facts").textContent = "FluxDesk is being published right now. Please open this page again in a little while.";
      for (const steps of panel.querySelectorAll(".next")) steps.hidden = true;
      return;
    }
    const best = system === "linux" ? "flatpak" : "full", other = { x64: "arm64", arm64: "x64" }[chip];
    for (const steps of panel.querySelectorAll(".next")) steps.hidden = steps.dataset.system !== system;
    if (!chip) {
      // Never guess on a Mac. The app for Apple silicon does not open on an Intel one.
      at("get-title").textContent = "Which Mac is this?";
      at("get-buttons").replaceChildren(link("macos-arm64-full", "Apple silicon", "btn"), link("macos-x64-full", "Intel", "btn"));
      at("get-facts").textContent = "Open the Apple menu and choose About This Mac. It names a chip such as Apple M2, or an Intel processor.";
      return;
    }
    for (const one of panel.querySelectorAll("[data-chip]")) one.hidden = one.dataset.chip !== chip;
    const key = `${system}-${chip}-${best}`, button = link(key, `Download for ${systems[system]}`, "btn");
    at("get-title").textContent = `${systems[system]}, ${chips[system][chip]}`;
    if (!button.href) {
      // The rest of this release is out already.
      at("get-buttons").replaceChildren(); at("get-status").textContent = "";
      at("get-facts").textContent = `Version ${data.version} for this computer follows shortly. Please open this page again in a little while.`;
      at("get-more").replaceChildren("Another computer? ", Object.assign(document.createElement("a"), { href: "#all", textContent: "All packages" }));
      for (const steps of panel.querySelectorAll(".next")) steps.hidden = true;
      return;
    }
    at("get-buttons").replaceChildren(button);
    at("get-facts").replaceChildren(`Version ${data.version}, ${size(key)}. `, system === "linux" ? link(`linux-${chip}-full`, "Tarball for Ubuntu 26.04") : link(`${system}-${chip}-lite`, `Smaller Lite edition, ${size(`${system}-${chip}-lite`)}`));
    at("get-more").replaceChildren("Another computer? ", link(`${system}-${other}-${best}`, `${systems[system]} with ${chips[system][other]}`), " or ", Object.assign(document.createElement("a"), { href: "#all", textContent: "all packages" }), ".");
  };
  const wanted = location.hash === "#start";
  // Going back or reloading must not download again.
  if (wanted) history.replaceState(null, "", location.pathname);
  const found = computer(), checked = newest().catch(() => {});
  found.then(one => { show(one); late = () => show(one); });
  // The panel is there at once. Only a download that starts by itself waits a moment for the newest version.
  if (wanted) Promise.all([found, Promise.race([checked, new Promise(done => setTimeout(done, 2000))])]).then(([one]) => {
    if (!one.chip || data.gone || !at("get-buttons").firstElementChild?.href) return;
    at("get-status").textContent = "Your download starts now. If it does not, use the button above.";
    location.assign(at("get-buttons").firstElementChild.href);
  });
}
