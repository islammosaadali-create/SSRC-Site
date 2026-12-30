// Sport needs tool: draws the picker and one sport's profile from the data that build.py
// puts in the page (source/sport_needs.json, already reduced to the page's language).
{
  const ICONS = {
    football: '<circle cx="24" cy="24" r="18"/><path d="M24 15l8 6-3 9H19l-3-9zM24 15V6M32 21l9-3M29 30l6 8M19 30l-6 8M16 21l-9-3"/>',
    basketball: '<circle cx="24" cy="24" r="18"/><path d="M24 6v36M6 24h36M11 11c8 7 8 19 0 26M37 11c-8 7-8 19 0 26"/>',
    handball: '<path d="M5 42V8h38v34M5 16h38M5 25h38M5 34h38M15 8v34M24 8v34M33 8v34"/><circle cx="24" cy="29" r="7" fill="currentColor"/>',
    volleyball: '<circle cx="24" cy="24" r="18"/><path d="M24 24c0-8 4-14 10-15M24 24c-7 4-14 3-18-1M24 24c7 4 10 10 8 16M17 7c-3 6-2 13 1 19M41 19c-6-3-12-2-17 0M13 38c6-1 11-5 14-10"/>',
    swimming: '<circle cx="35" cy="17" r="4.5"/><path d="M7 25l12-11 8 11M4 33c4-4 7-4 10 0s7 4 10 0 7-4 10 0 7 4 10 0M4 41c4-4 7-4 10 0s7 4 10 0 7-4 10 0 7 4 10 0"/>',
    taekwondo: '<circle cx="13" cy="10" r="4.5"/><path d="M15 17l5 11 22-15M20 28l-5 15M15 19l-8 7M17 21l9-3"/>',
    tennis: '<ellipse cx="19" cy="18" rx="11" ry="13.5" transform="rotate(-40 19 18)"/><path d="M28 28l13 14M12 12l15 14M9 18l12 12M18 7l12 12M27 11L13 27M20 7L9 20M30 17L19 30"/><circle cx="39" cy="12" r="4" fill="currentColor"/>',
    squash: '<circle cx="17" cy="16" r="11"/><path d="M22 26l3 5M27 22l1 7M25 31l3-2M26.5 30l12 14M11 7v18M17 5v22M23 7v18M7 12h20M7 20h20"/><circle cx="38" cy="26" r="3" fill="currentColor"/>'
  };

  window.sportNeeds = (root, D) => {
    const { ui: U, components: C, sports: S, refs: R, lang } = D;
    const $ = s => root.querySelector(s);
    const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/(\d) %/g, "$1\u00a0%");
    // French, German and Spanish write 18,6 % where English writes 18.6%.
    const num = v => esc(["fr", "de", "es"].includes(lang) ? v.replace(/(\d)\.(\d)/g, "$1,$2").replace(/(\d)%/g, "$1\u00a0%") : v);
    const sep = lang === "fr" ? "\u00a0: " : ": ";
    const line = s => lang === "fr" || lang === "es" ? s.line[0].toLowerCase() + s.line.slice(1) : s.line;   // no capital after a colon in French or Spanish
    let cur = 0, cmp = "", order = [];

    const cite = k => {
      let i = order.indexOf(k);
      if (i < 0) i = order.push(k) - 1;
      return `<sup><a href="#ref-${k}" aria-label="${U.source} ${i + 1}">[${i + 1}]</a></sup>`;
    };
    const rich = t => esc(t).replace(/ ?\[([a-z]+)\]/g, (m, k) => R[k] ? cite(k) : m);
    const plain = t => t.replace(/ ?\[[a-z]+\]/g, "");
    const list = a => a.map(x => `<li>${rich(x)}</li>`).join("");
    const numbers = a => a.map(n => `<div><b>${num(n.value)}</b><span>${esc(n.text)}${cite(n.ref)}</span></div>`).join("");
    const ranked = s => Object.keys(C).sort((a, b) => s.fitness[b].score - s.fitness[a].score);
    const pct = v => num(Math.round(v) + "%");

    const energy = p => {
      const parts = [["a", U.aerobic, p[0]], ["b", U.lactic, p[1]], ["c", U.phosphagen, p[2]]];
      return `<div class="sn-split" role="img" aria-label="${parts.map(x => `${x[1]} ${pct(x[2])}`).join(", ")}">${parts.map(x => `<span class="sn-${x[0]}" style="width:${x[2]}%">${x[2] > 8 ? pct(x[2]) : ""}</span>`).join("")}</div>
<div class="sn-key">${parts.map(x => `<span class="sn-k${x[0]}">${x[1]}${x[2] > 8 ? "" : " " + pct(x[2])}</span>`).join("")}</div>`;
    };

    const draw = () => {
      const s = S[cur], o = S.find(x => x.id === cmp && x !== s);
      order = [];
      $(".sn-pick").innerHTML = S.map((x, i) => `<button type="button" data-i="${i}" aria-pressed="${i === cur}"><svg viewBox="0 0 48 48" aria-hidden="true">${ICONS[x.id] || ""}</svg><span>${esc(x.name)}</span></button>`).join("");
      const comp = k => {
        const v = s.fitness[k];
        return `<div><h3>${C[k]}<i>${v.score}/5</i></h3><div class="sn-bar${v.score === 5 ? " sn-hi" : ""}"><i style="width:${v.score * 20}%"></i></div>${o ? `<div class="sn-bar sn-two" title="${esc(o.name)} ${o.fitness[k].score}/5"><i style="width:${o.fitness[k].score * 20}%"></i></div>` : ""}<p>${rich(v.why)}</p></div>`;
      };
      const parts = [
        `<div class="sn-lead"><div><h2>${esc(s.name)}${sep}${esc(line(s))}</h2><p>${esc(s.who)}</p></div><button class="btn sn-copy" type="button" aria-live="polite">${U.copy}</button></div><div class="sn-nums">${numbers(s.numbers)}</div>`,
        `<h2>${U.fitness}</h2><p class="sn-sub">${U.fitness_note}</p>
<div class="sn-cmp"><label for="sn-cmp">${U.compare}</label><select id="sn-cmp"><option value="">${U.no_compare}</option>${S.filter(x => x !== s).map(x => `<option value="${x.id}"${o === x ? " selected" : ""}>${esc(x.name)}</option>`).join("")}</select>${o ? `<span>${U.grey}${sep}${esc(o.name)}</span>` : ""}</div>
<div class="sn-fit">${ranked(s).map(comp).join("")}</div>`,
        `<h2>${U.energy}</h2>${s.energy_split ? energy(s.energy_split) : ""}<p class="sn-text">${rich(s.energy)}</p>`,
        `<h2>${U.movements}</h2><p class="sn-sub">${U.movements_note}</p><div class="sn-mov">${s.movements.map(m => `<div><h3>${esc(m.name)}</h3><p><small>${U.in_sport}</small>${rich(m.sport)}</p><p><small>${U.in_gym}</small>${rich(m.gym)}</p></div>`).join("")}</div>`,
        `<h2>${esc(s.roles_heading)}</h2><div class="sn-roles">${s.roles.map(p => `<div><h3>${esc(p.name)}</h3><p>${rich(p.text)}</p></div>`).join("")}</div>`,
        `<div class="sn-cols"><div><h2>${U.injuries}</h2><div class="sn-nums sn-inj">${numbers(s.injury_numbers)}</div><p>${rich(s.injuries)}</p></div><div><h2>${U.prevention}</h2><ul class="sn-list">${list(s.prevention)}</ul></div></div>`,
        `<div class="sn-cols"><div><h2>${U.programme}</h2><ul class="sn-list">${list(s.programme)}</ul></div><div><h2>${U.tests}</h2><ul class="sn-tests">${s.tests.map(t => `<li><bdi lang="en">${esc(t.name)}</bdi><span>${esc(t.measures)}</span></li>`).join("")}</ul></div></div>`
      ];
      parts.push(`<div class="sn-caution"><h2>${U.caution}</h2><p>${U.caution_text}</p></div><h2>${U.sources}</h2><p class="sn-sub">${U.sources_note}</p><ol class="sn-src">${order.map(k => `<li id="ref-${k}"><a href="${R[k].url}" lang="en" dir="ltr" rel="noopener" target="_blank">${esc(R[k].label)}. ${esc(R[k].title)}.</a><em>${R[k].full ? U.read_full : U.read_abstract}</em></li>`).join("")}</ol>`);
      $(".sn-out").innerHTML = parts.map((h, i) => `<section class="${i % 2 ? "band alt" : "band"}"><div class="wrap sn-sec">${h}</div></section>`).join("");
      // Keep the chosen sport when the reader changes the language.
      document.querySelectorAll(".langlist a").forEach(a => { a.hash = s.id; });
    };

    const summary = () => {
      const s = S[cur], block = (t, a) => ["", t, ...a.map(x => "- " + x)];
      return [U.sum_title + sep + s.name, s.line,
        ...block(U.sum_fitness, ranked(s).map(k => C[k] + sep + s.fitness[k].score)),
        ...block(U.sum_movements, s.movements.map(m => m.name + sep + plain(m.gym))),
        ...block(U.prevention, s.prevention.map(plain)),
        ...block(U.sum_programme, s.programme.map(plain)),
        ...block(U.sum_tests, s.tests.map(t => t.name + sep + t.measures))].join("\n");
    };

    const fromHash = () => S.findIndex(x => "#" + x.id === location.hash);
    root.onclick = async e => {
      const b = e.target.closest(".sn-pick button");
      if (b) {
        cur = +b.dataset.i;
        draw();
        history.replaceState(null, "", "#" + S[cur].id);
        $(`.sn-pick [data-i="${cur}"]`).focus({ preventScroll: true });
        return;
      }
      const c = e.target.closest(".sn-copy");
      if (c) {
        try { await navigator.clipboard.writeText(summary()); c.textContent = U.copied; }
        catch { c.textContent = U.copy_failed; }
      }
    };
    root.onchange = e => {
      if (e.target.id === "sn-cmp") { cmp = e.target.value; draw(); $("#sn-cmp").focus(); }
    };
    window.onhashchange = () => { const i = fromHash(); if (i >= 0 && i !== cur) { cur = i; draw(); } };
    cur = Math.max(0, fromHash());
    draw();
  };

  const data = document.getElementById("sn-data");
  if (data) window.sportNeeds(document.getElementById("sn"), JSON.parse(data.textContent));
}
