// Exam Paper: renders site/catalog.json (made by site/build.py) into the shelf and subject pages.
(() => {
  const view = document.getElementById("view");
  const viewer = document.getElementById("viewer");
  const viewerImg = document.getElementById("viewer-img");
  const viewerCaption = document.getElementById("viewer-caption");
  const viewerOpen = document.getElementById("viewer-open");
  const viewerDl = document.getElementById("viewer-dl");
  const UPLOAD_API = (location.hostname === "localhost" && localStorage.getItem("api")) || "https://exam-paper-upload.vercel.app/api";
  // Paused on 2 Dec 2026 (his call: nobody uploads). Off means no camera button, no "Just landed", no alerts and no
  // admin sign-in, and the site never calls the upload service: its "Just landed" check every minute had used 75% of
  // the free Vercel Blob allowance. Hidden papers now come from site/hidden.json (in catalog.json). true turns it all back on.
  const UPLOADS = false;
  let data = null;
  let landed = [];
  let gallery = { items: [], index: 0, label: "" };

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const plural = (n, one, many = one + "s") => `${n} ${n === 1 ? one : many}`;
  const fileName = (path) => path.split("?")[0].split("/").pop();

  const icon = {
    arrow: '<svg class="arrow" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    back: '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    open: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    download: '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    search: '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    trash: '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M5 7h14M10 7V4.5h4V7M7 7l1 13h8l1-13M10.5 11v5.5M13.5 11v5.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    eyeOff: '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M3 3l18 18M10.6 6.1A9.7 9.7 0 0 1 12 6c5 0 8.5 4.4 9.5 6-.4.7-1.3 1.9-2.5 3.1M6.6 7.6C4.6 8.9 3.2 10.8 2.5 12c1 1.6 4.5 6 9.5 6 1.6 0 3-.4 4.3-1.1M9.9 10a3 3 0 0 0 4.2 4.2" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    eye: '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M2.5 12c1-1.6 4.5-6 9.5-6s8.5 4.4 9.5 6c-1 1.6-4.5 6-9.5 6s-8.5-4.4-9.5-6z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.9"/></svg>',
    paper: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M14 3H7a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1V7zM14 3v4h4M9 12h6M9 16h6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    check: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M14 3H7a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1V7zM14 3v4h4M9 14l2 2 4-4" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    play: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M10 8.6v6.8l5.6-3.4z" fill="currentColor"/></svg>',
    print: '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M7 9V4h10v5M7 17H5a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2M7 14h10v6H7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    edit: '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16zM13.5 6.5l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  };

  const codesOf = (s) => {
    const codes = new Set();
    [...s.solved, ...s.questions].forEach((p) => (p.title.match(/Q\.P\. (\w+)/g) || []).forEach((c) => codes.add(c.replace("Q.P. ", ""))));
    return [...codes];
  };

  function subjectTile(s, i) {
    const codes = codesOf(s);
    const solved = s.solved.length, qs = s.questions.length;
    const counts = [
      solved ? `<span class="count count--solved">${solved} solved</span>` : "",
      qs ? `<span class="count">${plural(qs, "question paper")}</span>` : "",
      !solved && !qs ? '<span class="count count--none">Nothing here yet</span>' : "",
    ].join("");
    const sub = s.semester ? s.semester : codes.length ? `Q.P. ${codes.slice(0, 3).join(", ")}` : "No paper code yet";
    const search = [s.name, ...codes].join(" ").toLowerCase();
    return `<li style="--i:${i}"><a class="subject" href="#/${esc(s.id)}" data-search="${esc(search)}">
      <span class="subject__name">${esc(s.name)}</span>
      <span class="subject__codes">${esc(sub)}</span>
      <span class="subject__foot"><span class="counts">${counts}</span>${icon.arrow}</span>
    </a></li>`;
  }

  function courseTile(c, i) {
    const mins = Math.round(c.videos.reduce((n, v) => n + v.minutes, 0));
    const meta = [plural(c.videos.length, "lesson"), `${mins} min`, c.guide.length ? "study guide" : ""].filter(Boolean).join(" · ");
    return `<li style="--i:${i}"><a class="course" href="#/${esc(c.id)}">
      <span class="course__play" aria-hidden="true">${icon.play}</span>
      <span class="course__name">${esc(c.name)}</span>
      <span class="course__meta">${esc(meta)}</span>
    </a></li>`;
  }

  // A swipe row of video courses (home page, and on the subject the courses belong to).
  // On home the count becomes a link to the Videos page.
  const courseRow = (list, id, title, all = false) => list.length ? `<section class="courses" aria-labelledby="${id}">
      <div class="courses__head"><h2 id="${id}">${icon.play}${esc(title)}</h2>${all
        ? `<a class="courses__all" href="#/videos">See all ${list.length}</a>`
        : `<span>${plural(list.length, "course")}${list.length > 1 ? " · swipe" : ""}</span>`}</div>
      <ul class="course-row">${list.map((c, i) => courseTile(c, i)).join("")}</ul></section>` : "";

  const printTip = `<p class="tip">${icon.print}<span>Printing nine pages to a sheet? Print the <strong>PDF</strong>, not the page images. The PDF stays sharp; the images go blurry when shrunk.</span></p>`;

  function renderHome() {
    document.title = "Exam Paper · III B.Com solved papers";
    const solved = data.subjects.reduce((n, s) => n + seen(s).solved.length, 0);
    view.innerHTML = `
      <section class="intro">
        ${helloChip()}
        <h1>III B.Com solved papers, ready to print.</h1>
        <p>Pick a subject for its solved papers (${solved} so far) and question papers, or watch the video lessons.</p>
      </section>
      <section class="landed" id="landed" aria-labelledby="h-landed" hidden></section>
      ${courseRow(data.courses || [], "h-courses", "Video lessons", true)}
      <h2 class="sr-only" id="h-subjects">Subjects</h2>
      <div class="find">
        <label for="q">Find a subject</label>
        ${icon.search}
        <input id="q" type="search" placeholder="Subject or paper code" autocomplete="off" enterkeyhint="search">
      </div>
      <ul class="shelf" id="shelf">${data.subjects.map((s, i) => subjectTile(seen(s), i)).join("")}</ul>
      <p class="no-match" id="no-match" hidden>No subject matches that. Try a paper code like 54321.</p>
      ${data.earlier.length ? `<section class="earlier"><h2>Earlier semesters</h2><ul class="shelf">${data.earlier.map((s, i) => subjectTile(seen(s), i)).join("")}</ul></section>` : ""}`;
    renderLanded();
    loadLanded();
    const q = document.getElementById("q");
    q.addEventListener("input", () => {
      const term = q.value.trim().toLowerCase();
      let shown = 0;
      document.querySelectorAll("#shelf .subject").forEach((a) => {
        const hit = !term || a.dataset.search.includes(term);
        a.parentElement.hidden = !hit;
        shown += hit;
      });
      document.getElementById("no-match").hidden = shown > 0;
    });
  }

  function thumbs(items, label, download = false) {
    if (!items.length) return "";
    const key = encodeURIComponent(JSON.stringify(items.map((x) => ({ f: x.full, v: x.view || x.full }))));
    return `<div class="pages" role="list">${items.map((x, i) => `
      <div class="pages__item" role="listitem">
        <button type="button" class="thumb" data-gallery="${key}" data-index="${i}" data-label="${esc(label)}" aria-label="${esc(label)}, page ${i + 1}: view image">
          <img src="${esc(x.thumb)}" alt="" loading="lazy" decoding="async" width="112" height="158">
        </button>
        <span class="pages__label">Page ${i + 1}</span>
        ${download ? `<a class="pages__dl" href="${esc(x.full)}" download="${esc(fileName(x.full))}" aria-label="Download page ${i + 1} as PNG">${icon.download}PNG</a>` : ""}
      </div>`).join("")}</div>`;
  }

  function versionBlock(v, label) {
    const meta = [plural(v.pdf_pages, "page"), v.pdf_size, v.images.length ? plural(v.images.length, "PNG page") : ""].filter(Boolean);
    return `<section class="version">
      <div class="version__head">
        <h3 class="version__title">${esc(v.label)}</h3>
        <p class="paper__meta">${meta.map((m) => `<span>${esc(m)}</span>`).join("")}</p>
      </div>
      <div class="actions">
        <a class="btn btn--primary" href="${esc(v.pdf)}" target="_blank" rel="noopener">${icon.open}Open PDF</a>
        <a class="btn" href="${esc(v.pdf)}" download="${esc(fileName(v.pdf))}">${icon.download}Download PDF</a>
      </div>
      ${thumbs(v.images, `${label}, ${v.label.split(",")[0].toLowerCase()}`, true)}
    </section>`;
  }

  // The answers half of a paper: the note on which questions were answered, then each version.
  function answersPanel(p, subject) {
    const label = `${subject.name}, ${p.title}`;
    return `${adminBar(paperKey(p), `${label} (answers)`)}
      <p class="paper__meta"><span>Updated ${esc(p.updated)}</span><span>${plural(p.versions.length, "version")}</span></p>
      ${p.answered ? `<p class="paper__note">${esc(p.answered)}</p>` : ""}
      ${p.versions.map((v) => versionBlock(v, label)).join("")}`;
  }

  // The question-paper half: photos, or a PDF to open or download.
  function questionPanel(q, subject) {
    const label = `${subject.name}, ${q.title}`;
    const bar = adminBar(questionKey(q), label);
    if (q.photos) {
      return `${bar}<p class="paper__meta"><span>${plural(q.photos.length, "photo")}</span></p>
        ${thumbs(q.photos.map((f) => (typeof f === "string" ? { full: f, thumb: f } : f)), label)}`;
    }
    return `${bar}<p class="paper__meta"><span>${plural(q.pdf_pages, "page")}</span><span>${esc(q.pdf_size)}</span></p>
      <div class="actions">
        <a class="btn btn--primary" href="${esc(q.pdf)}" target="_blank" rel="noopener">${icon.open}Open PDF</a>
        <a class="btn" href="${esc(q.pdf)}" download="${esc(fileName(q.pdf))}" aria-label="Download ${esc(q.title)}">${icon.download}Download PDF</a>
      </div>`;
  }

  // One entry per paper: a solved paper and its question paper are joined when their titles match
  // ("Q.P. 54323, ..." and "Q.P. 54323, ..." or "... (photo)"). Leftover question papers stand alone.
  function papersOf(s) {
    const bare = (t) => t.replace(/ \(photo\)$/, "");
    const left = [...s.questions];
    const items = s.solved.map((p) => {
      const i = left.findIndex((q) => bare(q.title) === p.title);
      return { title: p.title, answers: p, question: i < 0 ? null : left.splice(i, 1)[0] };
    });
    left.forEach((q) => items.push({ title: bare(q.title), answers: null, question: q }));
    const rank = (t) => /^Q\.P\./.test(t) ? 0 : /^College model/.test(t) ? 1 : /Bank$/.test(t) ? 2 : 3;
    return items.map((x, n) => ({ ...x, n })).sort((a, b) => rank(a.title) - rank(b.title) || a.n - b.n);
  }

  const itemId = (x) => x.answers ? paperKey(x.answers) : questionKey(x.question);
  const opened = new Map(); // item id -> "question" | "answers" | "", kept across redraws

  function paperItem(x, subject) {
    const id = itemId(x);
    const off = (x.answers && hidden.has(paperKey(x.answers))) || (x.question && hidden.has(questionKey(x.question)));
    const pick = opened.get(id) || "";
    const tags = [
      x.question ? '<span class="tag">Question paper</span>' : "",
      x.answers ? '<span class="tag tag--answers">Answers</span>' : "",
    ].join("");
    const choice = (kind, text, have, none) => have
      ? `<button type="button" class="choice${pick === kind ? " is-on" : ""}" data-pick="${kind}" aria-pressed="${pick === kind}">
          <span class="choice__icon" aria-hidden="true">${kind === "question" ? icon.paper : icon.check}</span>
          <span class="choice__text">${text}</span></button>`
      : `<span class="choice is-none"><span class="choice__icon" aria-hidden="true">${kind === "question" ? icon.paper : icon.check}</span><span class="choice__text">${none}</span></span>`;
    return `<details class="item${off ? " is-hidden" : ""}" data-item="${esc(id)}"${opened.has(id) ? " open" : ""}>
      <summary>
        <span class="item__title">${esc(x.title)}</span>
        <span class="item__tags">${tags}</span>
        <svg class="item__chev" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </summary>
      <div class="item__body">
        <p class="item__ask">What do you want to see?</p>
        <div class="choices">
          ${choice("question", "Question paper", x.question, "No question paper")}
          ${choice("answers", "Answers", x.answers, "Not solved yet")}
        </div>
        ${x.question ? `<div class="panel" data-panel="question"${pick === "question" ? "" : " hidden"}>${questionPanel(x.question, subject)}</div>` : ""}
        ${x.answers ? `<div class="panel" data-panel="answers"${pick === "answers" ? "" : " hidden"}>${answersPanel(x.answers, subject)}</div>` : ""}
      </div>
    </details>`;
  }

  function renderSubject(s) {
    s = seen(s);
    document.title = `${s.name} · Exam Paper`;
    const items = papersOf(s);
    const counts = [plural(items.length, "paper"), `${s.solved.length} solved`].join(" · ");
    view.innerHTML = `
      <a class="crumb" href="#/">${icon.back}All subjects</a>
      <header class="page-head">
        <h1 tabindex="-1">${esc(s.name)}</h1>
        <p>${esc(s.semester ? `${s.semester} · ${counts}` : counts)}</p>
      </header>
      ${courseRow((data.courses || []).filter((c) => c.subject === s.id), "h-subject-videos", `${s.name} video lessons`)}
      <section class="section" aria-labelledby="h-papers">
        <h2 id="h-papers">Papers</h2>
        <p class="section__hint">Tap a paper, then choose the question paper or the answers.</p>
        ${items.length ? printTip : ""}
        ${items.length ? `<div class="items">${items.map((x) => paperItem(x, s)).join("")}</div>` : `<p class="empty">Nothing for ${esc(s.name)} yet.</p>`}
      </section>`;
    view.querySelectorAll("details.item").forEach((d) => d.addEventListener("toggle", () => {
      if (d.open) { if (!opened.has(d.dataset.item)) opened.set(d.dataset.item, ""); } else opened.delete(d.dataset.item);
    }));
    view.querySelector("h1").focus({ preventScroll: true });
    markSaved();
  }

  function renderCourse(c) {
    document.title = `${c.name} · Exam Paper`;
    const mins = Math.round(c.videos.reduce((n, v) => n + v.minutes, 0));
    view.innerHTML = `
      <a class="crumb" href="#/videos">${icon.back}All video lessons</a>
      <header class="page-head">
        <p class="course__kind">${icon.play}${esc(c.kind)}</p>
        <h1 tabindex="-1">${esc(c.name)}</h1>
        <p class="about" id="about">${esc(c.about)}</p>
        <button type="button" class="more" aria-controls="about" aria-expanded="false">Read more</button>
      </header>
      <section class="section" aria-labelledby="h-videos">
        <h2 id="h-videos">Video lessons</h2>
        <p class="section__hint">${plural(c.videos.length, "lesson")}, about ${mins} minutes. Tap a lesson to play it. A lesson you have played once also plays without internet.</p>
        <ol class="lessons">${c.videos.map((v, i) => `
          <li><details class="lesson">
            <summary><span class="lesson__n">${i + 1}</span><span class="lesson__title">${v.en ? `${esc(v.en)}<span class="lesson__hi" lang="hi">${esc(v.title)}</span>` : esc(v.title)}</span><span class="lesson__mins">${v.minutes} min</span></summary>
            <div class="lesson__body">
              <video controls playsinline preload="none" src="${esc(v.src)}"></video>
              <div class="actions">
                <a class="btn btn--small" href="${esc(v.src)}" download="${esc(fileName(v.src))}">${icon.download}Download (${esc(v.size)})</a>
                ${v.youtube ? `<a class="btn btn--small" href="https://youtu.be/${esc(v.youtube)}" target="_blank" rel="noopener">${icon.open}Watch in HD on YouTube</a>` : ""}
              </div>
            </div>
          </details></li>`).join("")}</ol>
      </section>
      ${c.guide.length ? `<section class="section" aria-labelledby="h-guide">
        <h2 id="h-guide">Study guide</h2>
        <p class="section__hint">Everything in the videos, plus the full exam answers for the six play summaries and four essays.</p>
        ${c.guide.map((g) => versionBlock(g, `${c.name} study guide`)).join("")}
      </section>` : ""}`;
    const more = view.querySelector(".more"), about = view.querySelector(".about");
    more.hidden = about.scrollHeight <= about.clientHeight + 2;  // short enough: no button
    more.addEventListener("click", () => {
      const open = about.classList.toggle("is-open");
      more.setAttribute("aria-expanded", String(open));
      more.textContent = open ? "Show less" : "Read more";
    });
    view.querySelectorAll("details.lesson").forEach((d) => d.addEventListener("toggle", () => {
      const v = d.querySelector("video");
      if (!d.open) v.pause();
    }));
    view.querySelector("h1").focus({ preventScroll: true });
    markSaved();
  }

  // ---- Videos tab: every course, grouped by the subject it belongs to.
  function renderVideos() {
    document.title = "Video lessons · Exam Paper";
    const courses = data.courses || [];
    const lessons = courses.reduce((n, c) => n + c.videos.length, 0);
    const hours = courses.reduce((n, c) => n + c.videos.reduce((m, v) => m + v.minutes, 0), 0) / 60;
    const groups = [...data.subjects, ...data.earlier]
      .map((s) => ({ id: s.id, name: s.name, list: courses.filter((c) => c.subject === s.id) }))
      .filter((g) => g.list.length);
    const rest = courses.filter((c) => !groups.some((g) => g.list.includes(c)));
    if (rest.length) groups.push({ id: "more", name: "More", list: rest });
    view.innerHTML = `
      <a class="crumb crumb--wide" href="#/">${icon.back}All subjects</a>
      <header class="page-head page-head--tab">
        <h1 tabindex="-1">Video lessons</h1>
        <p>${plural(courses.length, "course")} · ${plural(lessons, "lesson")} · about ${Math.round(hours)} hours. A lesson you have played once also plays without internet.</p>
      </header>
      ${groups.map((g) => `<section class="section" aria-labelledby="h-v-${esc(g.id)}">
        <h2 id="h-v-${esc(g.id)}">${esc(g.name)}</h2>
        <ul class="course-list">${g.list.map((c, i) => courseTile(c, i)).join("")}</ul>
      </section>`).join("")}`;
    view.querySelector("h1").focus({ preventScroll: true });
  }

  // ---- Search tab: subjects, papers (by title or code) and video lessons, all from catalog.json.
  let lastQuery = "";
  let pending = null;  // what to open after a search result is tapped: { item } on a subject page, { lesson } on a course page
  const fold = (t) => String(t || "").toLowerCase().replace(/[.,:;()·—–-]+/g, " ");

  function searchIndex() {
    const out = [];
    [...data.subjects, ...data.earlier].map(seen).forEach((s) => {
      const codes = codesOf(s);
      out.push({ group: "Subjects", icon: icon.arrow, title: s.name, meta: s.semester || (codes.length ? `Q.P. ${codes.join(", ")}` : ""),
        hay: [s.name, s.semester, ...codes].join(" "), href: `#/${s.id}` });
      papersOf(s).forEach((x) => out.push({ group: "Papers", icon: x.answers ? icon.check : icon.paper, title: x.title,
        meta: [s.name, x.answers ? "answers" : "", x.question ? "question paper" : ""].filter(Boolean).join(" · "),
        hay: `${s.name} ${x.title}`, href: `#/${s.id}`, item: itemId(x) }));
    });
    (data.courses || []).forEach((c) => {
      out.push({ group: "Video lessons", icon: icon.play, title: c.name, meta: `${c.kind} · ${plural(c.videos.length, "lesson")}`,
        hay: `${c.name} ${c.kind}`, href: `#/${c.id}` });
      c.videos.forEach((v, i) => out.push({ group: "Video lessons", icon: icon.play, title: v.en || v.title, hi: v.en ? v.title : "",
        meta: `${c.name} · lesson ${i + 1} · ${v.minutes} min`, hay: `${v.en || ""} ${v.title} ${c.name}`, href: `#/${c.id}`, lesson: i }));
    });
    return out.map((r) => ({ ...r, hay: fold(r.hay) }));
  }

  function renderSearch() {
    document.title = "Search · Exam Paper";
    view.innerHTML = `
      <a class="crumb crumb--wide" href="#/">${icon.back}All subjects</a>
      <header class="page-head page-head--tab">
        <h1>Search</h1>
        <p>Subjects, paper codes and video lessons.</p>
      </header>
      <div class="find find--page">
        <label for="sq" class="sr-only">Search</label>
        ${icon.search}
        <input id="sq" type="search" placeholder="54321, Goregaon, bank essay…" autocomplete="off" enterkeyhint="search" value="${esc(lastQuery)}">
      </div>
      <div id="results" class="results"></div>`;
    const index = searchIndex();
    const input = document.getElementById("sq");
    const box = document.getElementById("results");
    const draw = () => {
      const terms = fold(input.value).split(/\s+/).filter(Boolean);
      if (!terms.length) {
        box.innerHTML = '<p class="section__hint">Type a subject, a paper code like 54321, or a lesson name like Goregaon.</p>';
        return;
      }
      const hits = index.filter((r) => terms.every((t) => r.hay.includes(t)));
      if (!hits.length) { box.innerHTML = `<p class="empty" role="status">Nothing matches “${esc(input.value.trim())}”.</p>`; return; }
      const groups = ["Subjects", "Papers", "Video lessons"].map((g) => [g, hits.filter((r) => r.group === g)]).filter(([, l]) => l.length);
      const gid = (g) => `r-${g.toLowerCase().replace(/\W+/g, "-")}`;
      box.innerHTML = `<p class="sr-only" role="status">${plural(hits.length, "result")}</p>`
        + (groups.length > 1 ? `<div class="jump" aria-label="Jump to">${groups.map(([g, list]) => `<button type="button" class="jump__btn" data-jump="${gid(g)}">${g} <span>${list.length}</span></button>`).join("")}</div>` : "")
        + groups.map(([g, list]) => `
        <section class="results__group" id="${gid(g)}"><h2>${g} <span>${list.length}</span></h2>
          <ul class="hits">${list.map((r) => `<li><a class="hit${r.group === "Video lessons" ? " hit--video" : ""}" href="${esc(r.href)}"${r.item ? ` data-item-open="${esc(r.item)}"` : ""}${r.lesson != null ? ` data-lesson-open="${r.lesson}"` : ""}>
            <span class="hit__icon" aria-hidden="true">${r.icon}</span>
            <span class="hit__text"><span class="hit__title">${esc(r.title)}</span>${r.hi ? `<span class="hit__hi" lang="hi">${esc(r.hi)}</span>` : ""}<span class="hit__meta">${esc(r.meta)}</span></span>
          </a></li>`).join("")}</ul>
        </section>`).join("");
    };
    input.addEventListener("input", () => { lastQuery = input.value; draw(); });
    box.addEventListener("click", (e) => {
      const b = e.target.closest("[data-jump]");
      if (b) document.getElementById(b.dataset.jump).scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    });
    draw();
    input.focus({ preventScroll: true });
  }

  // A search result remembers what to open; the route opens it after drawing the page.
  view.addEventListener("click", (e) => {
    const a = e.target.closest(".hit");
    if (!a) return;
    pending = a.dataset.itemOpen ? { item: a.dataset.itemOpen } : a.dataset.lessonOpen ? { lesson: Number(a.dataset.lessonOpen) } : null;
    if (pending?.item && !opened.has(pending.item)) opened.set(pending.item, "");
  });

  function openPending() {
    const p = pending;
    pending = null;
    if (!p) return;
    const el = p.item != null
      ? [...view.querySelectorAll("details.item")].find((d) => d.dataset.item === p.item)
      : view.querySelectorAll("details.lesson")[p.lesson];
    if (!el) return;
    el.open = true;
    el.scrollIntoView({ block: "start" });
    el.querySelector("summary").focus({ preventScroll: true });
  }

  // ---- Bottom bar (phones): which tab the current page belongs to; tapping the current tab scrolls to the top.
  const tabbar = document.getElementById("tabbar");
  function markTab(id, s, c) {
    const tab = id === "videos" || c ? "videos" : id === "search" ? "search" : id === "admin" ? "" : "papers";
    tabbar.querySelectorAll("a").forEach((a) => {
      if (a.dataset.tab === tab) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
  }
  tabbar.addEventListener("click", (e) => {
    const a = e.target.closest("a");
    if (!a) return;
    const here = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
    if (a.getAttribute("href").replace(/^#\/?/, "") !== here) return;
    e.preventDefault();
    window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    if (a.dataset.tab === "search") document.getElementById("sq")?.focus({ preventScroll: true });
  });

  // ---- Offline: which PDFs are saved on this phone (opened at least once)
  function markSaved() {
    if (!("caches" in window)) return;
    if (!navigator.onLine) {
      // Previews that were never seen are not on the phone: hide them rather than show broken images.
      view.querySelectorAll(".thumb img").forEach(async (img) => {
        if (!(await caches.match(img.getAttribute("src")).catch(() => null))) img.closest(".pages__item").hidden = true;
      });
    }
    view.querySelectorAll(".version, [data-panel='question']").forEach(async (box) => {
      const open = box.querySelector(":scope > .actions a.btn--primary, .actions a.btn--primary");
      if (!open || box.querySelector(".saved-tag")) return;
      const hit = await caches.match(open.href).catch(() => null);
      const tag = document.createElement("span");
      if (hit) { tag.className = "saved-tag"; tag.textContent = "Saved on this phone"; }
      else if (!navigator.onLine) { tag.className = "saved-tag saved-tag--net"; tag.textContent = "Needs internet"; box.querySelector(".actions").classList.add("needs-net"); }
      else return;
      box.querySelector(".actions").before(tag);
    });
  }

  // Question paper / Answers buttons inside an opened paper.
  view.addEventListener("click", (e) => {
    const b = e.target.closest("[data-pick]");
    if (!b) return;
    const item = b.closest("details.item");
    const kind = b.dataset.pick;
    const now = opened.get(item.dataset.item) === kind ? "" : kind; // tap again to close
    opened.set(item.dataset.item, now);
    item.querySelectorAll("[data-pick]").forEach((x) => { x.classList.toggle("is-on", x.dataset.pick === now); x.setAttribute("aria-pressed", x.dataset.pick === now); });
    item.querySelectorAll("[data-panel]").forEach((p) => { p.hidden = p.dataset.panel !== now; });
  });

  function route() {
    if (!data) return;
    const id = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
    if (id === "no-alerts") {  // the owner opens #/no-alerts once on his own devices: they stop sending visit alerts
      try { localStorage.setItem("visit-mute", "1"); } catch { /* private mode */ }
      location.replace("#/");
      toast("This device no longer sends visit alerts to Discord.", false);
      return;
    }
    const s = [...data.subjects, ...data.earlier].find((x) => x.id === id);
    const c = (data.courses || []).find((x) => x.id === id);
    const draw = () => {
      id === "admin" ? renderAdmin() : id === "videos" ? renderVideos() : id === "search" ? renderSearch()
        : s ? renderSubject(s) : c ? renderCourse(c) : renderHome();
      view.classList.remove("view-enter");
      void view.offsetWidth;
      view.classList.add("view-enter");
    };
    draw();
    if (id !== "admin") track("page", document.title.split(" · ")[0]);
    markTab(id, s, c);
    window.scrollTo(0, 0);
    openPending();
  }

  // Page viewer
  function showPage() {
    const item = gallery.items[gallery.index];
    const src = typeof item === "string" ? item : item.f;  // original, for Open / Download
    viewerImg.src = typeof item === "string" ? item : item.v;  // lighter screen copy where there is one
    viewerImg.alt = `${gallery.label}, page ${gallery.index + 1}`;
    viewerCaption.textContent = `${gallery.label} · page ${gallery.index + 1} of ${gallery.items.length}`;
    viewerOpen.href = src;
    viewerDl.href = src;
    viewerDl.download = fileName(src);
    viewer.querySelectorAll("[data-step]").forEach((b) => {
      const next = gallery.index + Number(b.dataset.step);
      b.disabled = next < 0 || next >= gallery.items.length;
      b.hidden = gallery.items.length < 2;
    });
  }
  function step(n) {
    const next = gallery.index + n;
    if (next >= 0 && next < gallery.items.length) { gallery.index = next; showPage(); }
  }
  document.addEventListener("click", (e) => {
    const t = e.target.closest("[data-gallery]");
    if (!t) return;
    gallery = { items: JSON.parse(decodeURIComponent(t.dataset.gallery)), index: Number(t.dataset.index), label: t.dataset.label };
    showPage();
    viewer.showModal();
  });
  viewer.addEventListener("click", (e) => {
    if (e.target === viewer || e.target.closest("[data-close]")) viewer.close();
    const b = e.target.closest("[data-step]");
    if (b) step(Number(b.dataset.step));
  });
  viewer.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") step(1);
    if (e.key === "ArrowLeft") step(-1);
  });
  viewer.addEventListener("close", () => { viewerImg.removeAttribute("src"); });

  // ---- Just landed: question papers uploaded from the camera button, not solved yet
  const subjectName = (id) => ([...(data?.subjects || []), ...(data?.earlier || [])].find((s) => s.id === id) || {}).name || "Other";
  const when = (iso) => new Date(iso).toLocaleString("en-IN", { day: "numeric", month: "short", hour: "numeric", minute: "2-digit", timeZone: "Asia/Kolkata" });

  function renderLanded() {
    const box = document.getElementById("landed");
    if (!box) return;
    box.hidden = !landed.length;
    if (!landed.length) { box.innerHTML = ""; return; }
    box.innerHTML = `
      <div class="landed__head">
        <h2 id="h-landed">Just landed</h2>
        <p>${plural(landed.length, "question paper")} uploaded, waiting to be solved.</p>
      </div>
      <div class="qlist">${landed.map((u) => {
        const items = u.photos.map((f) => ({ full: f, thumb: f }));
        const meta = [subjectName(u.subject), when(u.uploaded), plural(u.photos.length, "photo")];
        return `<div class="qrow landed__item">
          <div><h3>${esc(u.note || `${subjectName(u.subject)} question paper`)}</h3>
          <p class="paper__meta">${meta.map((m) => `<span>${esc(m)}</span>`).join("")}</p>
          ${admin ? `<div class="admin-row"><button type="button" class="btn btn--small btn--danger" data-admin="remove-upload" data-id="${esc(u.id)}">${icon.trash}Remove</button></div>` : ""}</div>
          ${thumbs(items, `${subjectName(u.subject)}, uploaded ${when(u.uploaded)}`, true)}
        </div>`;
      }).join("")}</div>`;
  }

  // ---- Alerts: banner + tab count while the site is open, system notification if allowed
  const ownUploads = new Set();
  const store = {
    get: () => { try { return JSON.parse(localStorage.getItem("seen-landed") || "null"); } catch { return null; } },
    set: (ids) => { try { localStorage.setItem("seen-landed", JSON.stringify(ids)); } catch { /* private mode */ } },
  };
  const baseTitle = () => document.title.replace(/^\(\d+\) /, "");
  let unseen = 0;

  function toast(text, link = true) {
    const t = document.getElementById("toast");
    t.innerHTML = `<span>${esc(text)}</span>${link ? '<a href="#/">See it</a>' : ""}<button type="button" aria-label="Dismiss">✕</button>`;
    t.hidden = false;
    t.classList.remove("toast--in"); void t.offsetWidth; t.classList.add("toast--in");
    if (link) t.querySelector("a").onclick = () => { t.hidden = true; };
    t.querySelector("button").onclick = () => { t.hidden = true; };
    clearTimeout(toast.timer);
    toast.timer = setTimeout(() => { t.hidden = true; }, 12000);
  }

  function noticeNew(items) {
    const seen = store.get();
    const ids = items.map((u) => u.id);
    if (seen === null) { store.set(ids); return; } // first visit: nothing is "new" yet
    const fresh = items.filter((u) => !seen.includes(u.id) && !ownUploads.has(u.id));
    store.set([...new Set([...seen, ...ids])].slice(-200));
    if (!fresh.length) return;
    const u = fresh[0];
    const text = fresh.length === 1
      ? `New question paper just landed: ${subjectName(u.subject)}${u.note ? `, ${u.note}` : ""}.`
      : `${fresh.length} new question papers just landed.`;
    toast(text);
    if (document.hidden) {
      unseen += fresh.length;
      document.title = `(${unseen}) ${baseTitle()}`;
    }
    if ("Notification" in window && Notification.permission === "granted" && document.hidden) {
      try { new Notification("Exam Paper", { body: text, icon: u.photos[0], tag: u.id }); } catch { /* some phones allow only service-worker notifications */ }
    }
  }

  function loadLanded() {
    if (!UPLOADS) return;
    fetch(`${UPLOAD_API}/inbox`, { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : { items: [] }))
      .then((d) => { landed = d.items || []; renderLanded(); noticeNew(landed); takeHidden(d.hidden); })
      .catch(() => {});
  }

  if (UPLOADS) setInterval(() => { if (!document.hidden) loadLanded(); }, 60000);
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) return;
    unseen = 0;
    document.title = baseTitle();
    loadLanded();
  });

  const bell = document.getElementById("bell");
  function drawBell() {
    const on = Notification.permission === "granted";
    bell.setAttribute("aria-pressed", String(on));
    bell.classList.toggle("bell--on", on);
    document.getElementById("bell-label").textContent = on ? "Alerts on" : Notification.permission === "denied" ? "Alerts blocked" : "Alert me";
    bell.disabled = Notification.permission !== "default";
    bell.title = on ? "You will get a notification when a new paper lands while this site is open."
      : Notification.permission === "denied" ? "Notifications are blocked for this site in your browser settings." : "";
  }
  if (UPLOADS && "Notification" in window) {
    bell.hidden = false;
    drawBell();
    bell.addEventListener("click", () => Notification.requestPermission().then(drawBell));
  }

  // ---- Admin: only the site's owner signs in, at #/admin (no button for classmates).
  // Signed in, they can remove "Just landed" papers and hide or show any paper.
  const tokenStore = {
    get() { try { const t = JSON.parse(localStorage.getItem("admin-token") || "null"); return t && t.exp > Date.now() ? t : null; } catch { return null; } },
    set(t) { try { t ? localStorage.setItem("admin-token", JSON.stringify(t)) : localStorage.removeItem("admin-token"); } catch { /* private mode */ } },
  };
  let admin = tokenStore.get();
  // Sign-in and admin actions: the upload service while uploads were on; this site's own api/admin.mjs since 4 Dec 2026.
  const ADMIN_API = UPLOADS ? `${UPLOAD_API}/admin` : "api/admin";
  let hidden = new Set((() => { try { return JSON.parse(localStorage.getItem("hidden-items") || "[]"); } catch { return []; } })());

  const paperKey = (p) => `p:${(p.versions[0]?.pdf || "").split("/")[1] || ""}`;
  const photoPath = (f) => (typeof f === "string" ? f : f ? f.full.split("?")[0] : "");
  // Keys must stay the same as before photos had small previews: hidden papers are stored by them.
  const questionKey = (q) => `q:${q.pdf || photoPath((q.photos || [])[0])}`;
  // What a visitor sees of a subject: everything for the admin, hidden papers left out for everyone else.
  const seen = (s) => admin ? s : {
    ...s,
    solved: s.solved.filter((p) => !hidden.has(paperKey(p))),
    questions: s.questions.filter((q) => !hidden.has(questionKey(q))),
  };

  function adminBar(key, title) {
    if (!admin) return "";
    const off = hidden.has(key);
    return `<div class="admin-row">
      ${off ? '<span class="tag-hidden">Hidden from classmates</span>' : ""}
      <button type="button" class="btn btn--small" data-admin="${off ? "show" : "hide"}" data-key="${esc(key)}" data-title="${esc(title)}">
        ${off ? `${icon.eye}Show on the site` : `${icon.eyeOff}Hide from the site`}</button>
    </div>`;
  }

  function redraw() {
    const y = window.scrollY;
    route();
    window.scrollTo(0, y);
  }

  function takeHidden(keys) {
    if (!Array.isArray(keys)) return;
    const next = new Set(keys);
    if (next.size === hidden.size && [...next].every((k) => hidden.has(k))) return;
    hidden = next;
    try { localStorage.setItem("hidden-items", JSON.stringify([...hidden])); } catch { /* private mode */ }
    redraw();
  }

  function drawPill() { document.getElementById("admin-pill").hidden = !admin; }
  drawPill();

  function signOut() {
    admin = null;
    tokenStore.set(null);
    drawPill();
  }

  async function adminCall(body) {
    const r = await fetch(ADMIN_API, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${admin?.token || ""}` },
      body: JSON.stringify(body),
    });
    const d = await r.json().catch(() => ({}));
    if (r.status === 401) { signOut(); redraw(); }
    if (!r.ok) throw new Error(d.error || `That did not work (${r.status}).`);
    return d;
  }

  function hiddenList() {
    const all = [];
    for (const s of [...data.subjects, ...data.earlier]) {
      s.solved.forEach((p) => all.push({ key: paperKey(p), title: p.title, kind: "Solved paper", subject: s.name }));
      s.questions.forEach((q) => all.push({ key: questionKey(q), title: q.title, kind: "Question paper", subject: s.name }));
    }
    return all.filter((x) => hidden.has(x.key));
  }

  function renderAdmin() {
    document.title = "Admin · Exam Paper";
    if (!admin) {
      view.innerHTML = `
        <a class="crumb" href="#/">${icon.back}All subjects</a>
        <header class="page-head"><h1 tabindex="-1">Admin</h1><p>Only for the person who runs this site.</p></header>
        <form class="admin-form" id="admin-form" novalidate>
          <input class="sr-only" type="text" name="username" autocomplete="username" value="Exam Paper admin" tabindex="-1" aria-hidden="true" readonly>
          <div class="field"><label for="ad-pass">Password</label>
            <input id="ad-pass" type="password" autocomplete="current-password" required></div>
          <p class="sheet__status" id="ad-status" role="status"></p>
          <button type="submit" class="btn btn--primary btn--wide" id="ad-send">Sign in</button>
        </form>`;
      const f = document.getElementById("admin-form");
      const st = document.getElementById("ad-status");
      const send = document.getElementById("ad-send");
      f.addEventListener("submit", async (e) => {
        e.preventDefault();
        const password = document.getElementById("ad-pass").value;
        if (!password) { st.textContent = "Type the password."; return; }
        send.disabled = true;
        st.textContent = "Signing in…";
        try {
          const r = await fetch(UPLOADS ? `${UPLOAD_API}/login` : ADMIN_API, {
            method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ action: "login", password }),
          });
          const d = await r.json().catch(() => ({}));
          if (!r.ok) throw new Error(d.error || `Sign-in failed (${r.status}).`);
          admin = { token: d.token, exp: d.exp };
          tokenStore.set(admin);
          drawPill();
          route();
          toast("Signed in. Hide buttons now show on every paper.", false);
        } catch (err) {
          st.textContent = err.message;
          send.disabled = false;
          document.getElementById("ad-pass").select();
        }
      });
      document.getElementById("ad-pass").focus();
      return;
    }
    renderDashboard();
  }

  // ---- Owner dashboard (#/admin, signed in): counts kept by api/visit.mjs in Upstash Redis (his request, 4 Dec 2026).
  let dashDays = 7;
  const fmtN = (n) => Number(n || 0).toLocaleString("en-IN");
  const ist = (ms, o) => new Date(ms).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", ...o });
  const ago = (ms) => {
    const m = Math.round((Date.now() - ms) / 60000);
    return m < 1 ? "just now" : m < 60 ? `${m} min ago` : m < 1440 ? `${Math.round(m / 60)} h ago` : ist(ms, { day: "numeric", month: "short" });
  };
  const DIM_NAMES = { kind: "Device", os: "System", browser: "Browser", city: "City", ref: "Came from", page: "First page opened", app: "Opened as", net: "Network" };

  function tile(label, value, sub = "") {
    return `<div class="dash-tile"><p class="dash-tile__label">${esc(label)}</p><p class="dash-tile__value">${esc(value)}</p>${sub ? `<p class="dash-tile__sub">${esc(sub)}</p>` : ""}</div>`;
  }

  // Visits per day: one series, bars from the baseline, a tooltip per bar.
  function dayChart(perDay) {
    const W = Math.round(Math.max(300, Math.min(720, view.clientWidth || 720))), H = W < 500 ? 180 : 200, pad = { l: 34, r: 8, t: 12, b: 26 };
    const max = Math.max(4, ...perDay.map((d) => d.visits));
    const step = Math.pow(10, Math.floor(Math.log10(max)));
    const top = Math.ceil(max / step) * step;
    const iw = W - pad.l - pad.r, ih = H - pad.t - pad.b;
    const bw = iw / perDay.length, gap = Math.min(6, bw * 0.25);
    const y = (v) => pad.t + ih - (v / top) * ih;
    const every = Math.ceil(perDay.length / Math.max(3, Math.floor(W / 80)));
    const grid = [0, top / 2, top].map((v) => `<line x1="${pad.l}" x2="${W - pad.r}" y1="${y(v)}" y2="${y(v)}" class="dash-grid"/>
      <text x="${pad.l - 6}" y="${y(v) + 4}" text-anchor="end" class="dash-axis">${fmtN(v)}</text>`).join("");
    const bars = perDay.map((d, i) => {
      const x = pad.l + i * bw + gap / 2, h = Math.max(0, pad.t + ih - y(d.visits));
      const label = ist(new Date(`${d.day}T12:00:00+05:30`).getTime(), { day: "numeric", month: "short" });
      const tip = `${label}: ${d.visits} visits, ${d.unique} people, ${d.new} new${d.hellos ? `, ${d.hellos} student cards` : ""}`;
      const r = Math.min(4, (bw - gap) / 2, h);
      const path = h > 0 ? `M${x},${pad.t + ih} v${-(h - r)} q0,${-r} ${r},${-r} h${bw - gap - 2 * r} q${r},0 ${r},${r} v${h - r} z` : "";
      return `<g class="dash-bar"><title>${esc(tip)}</title>
        <rect x="${pad.l + i * bw}" y="${pad.t}" width="${bw}" height="${ih}" fill="transparent"/>
        ${path ? `<path d="${path}"/>` : ""}
        ${i % every === 0 || i === perDay.length - 1 ? `<text x="${x + (bw - gap) / 2}" y="${H - 8}" text-anchor="middle" class="dash-axis">${esc(label)}</text>` : ""}</g>`;
    }).join("");
    return `<svg class="dash-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Visits per day">${grid}${bars}</svg>`;
  }

  function barList(rows, unit = "") {
    if (!rows.length) return '<p class="empty">Nothing yet.</p>';
    const max = rows[0][1] || 1;
    return `<ol class="dash-list">${rows.map(([k, n]) => `<li>
      <span class="dash-list__name">${esc(k)}</span><span class="dash-list__n">${fmtN(n)}${unit}</span>
      <span class="dash-list__bar" style="width:${Math.max(2, (n / max) * 100)}%"></span></li>`).join("")}</ol>`;
  }

  function membersTable(list, q) {
    const f = q.trim().toLowerCase();
    const rows = f ? list.filter((m) => `${m.name} ${m.course} ${m.college} ${m.place}`.toLowerCase().includes(f)) : list;
    if (!rows.length) return '<p class="empty">No student matches.</p>';
    return `<div class="dash-table-wrap"><table class="dash-table">
      <thead><tr><th>Name</th><th>Course</th><th>College</th><th>Place</th><th>Visits</th><th>Last seen</th><th>Joined</th></tr></thead>
      <tbody>${rows.map((m) => `<tr><td>${esc(m.name)}</td><td>${esc(m.course)}</td><td>${esc(m.college || "–")}</td><td>${esc(m.place || "–")}</td>
        <td class="num">${fmtN(m.visits)}</td><td>${esc(ago(m.last))}</td><td>${m.first ? esc(ist(m.first, { day: "numeric", month: "short" })) : "–"}</td></tr>`).join("")}</tbody>
    </table></div>`;
  }

  function membersCsv(list) {
    const cell = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
    const lines = [["Name", "Course", "College", "Place", "Device", "Visits", "Last seen", "Joined"].map(cell).join(",")]
      .concat(list.map((m) => [m.name, m.course, m.college, m.place, m.device, m.visits, ist(m.last), m.first ? ist(m.first) : ""].map(cell).join(",")));
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([lines.join("\n")], { type: "text/csv" }));
    a.download = `bcom3-students-${new Date().toISOString().slice(0, 10)}.csv`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }

  async function renderDashboard() {
    const until = new Date(admin.exp).toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" });
    view.innerHTML = `
      <a class="crumb" href="#/">${icon.back}All subjects</a>
      <header class="page-head dash-head"><div><h1 tabindex="-1">Dashboard</h1><p>Signed in on this device until ${esc(until)}.</p></div>
        <div class="dash-range" role="group" aria-label="Time range">${[7, 30, 90].map((d) => `<button type="button" class="btn btn--small${d === dashDays ? " is-on" : ""}" data-days="${d}" aria-pressed="${d === dashDays}">${d} days</button>`).join("")}</div>
      </header>
      <div id="dash"><p class="loading">Loading the numbers…</p></div>
      <button type="button" class="btn" id="ad-out">Sign out on this device</button>`;
    document.getElementById("ad-out").addEventListener("click", () => { signOut(); route(); toast("Signed out.", false); });
    view.querySelectorAll("[data-days]").forEach((b) => b.addEventListener("click", () => { dashDays = Number(b.dataset.days); renderDashboard(); }));
    const box = document.getElementById("dash");
    let d;
    try { d = await adminCall({ action: "stats", days: dashDays }); }
    catch (err) { box.innerHTML = `<p class="notice">${esc(err.message)}</p>${controlsHtml(siteCtl)}`; wireControls(box); return; }
    if (location.hash.replace(/^#\/?/, "") !== "admin" || !admin) return;
    siteCtl = d.controls;
    const sum = (k) => d.perDay.reduce((n, x) => n + x[k], 0);
    const today = d.perDay[d.perDay.length - 1];
    const courses = {};
    d.members.forEach((m) => { courses[m.course] = (courses[m.course] || 0) + 1; });
    const colleges = {};
    d.members.forEach((m) => { const c = (m.college || "Not given").trim(); colleges[c] = (colleges[c] || 0) + 1; });
    const active = d.members.filter((m) => Date.now() - m.last < 7 * 86400e3).length;
    box.innerHTML = `
      <div class="dash-tiles">
        ${tile("Visits today", fmtN(today.visits), `${fmtN(today.unique)} people`)}
        ${tile(`Visits, last ${d.days} days`, fmtN(sum("visits")), `${fmtN(d.uniqueRange)} different people`)}
        ${tile("New visitors", fmtN(sum("new")), `last ${d.days} days`)}
        ${tile("Students", fmtN(d.members.length), `${fmtN(active)} came this week`)}
        ${tile("People ever", fmtN(d.uniqueAll), "since counting began")}
      </div>

      <section class="section" aria-labelledby="h-traffic">
        <h2 id="h-traffic">Traffic</h2>
        <p class="section__hint">Visits per day (India time). One visit is one browser session; a reload within 10 minutes is not counted again. On a computer, point at a bar for the details.</p>
        ${dayChart(d.perDay)}
        <div class="dash-grid2">${Object.keys(DIM_NAMES).map((k) => `<div class="dash-card"><h3>${esc(DIM_NAMES[k])}</h3>${barList(d.dims[k] || [])}</div>`).join("")}</div>
      </section>

      <section class="section" aria-labelledby="h-pop">
        <h2 id="h-pop">Popular content</h2>
        <p class="section__hint">How many times each paper, PDF, video and page was opened in the last ${d.days} days (each person counted once per visit).</p>
        <div class="dash-card">${barList(d.popular.slice(0, 30))}</div>
      </section>

      <section class="section" aria-labelledby="h-mem">
        <h2 id="h-mem">Members</h2>
        <p class="section__hint">Everyone who filled in the "Who's studying today?" card: ${Object.entries(courses).map(([c, n]) => `${fmtN(n)} ${esc(c)}`).join(", ") || "none yet"}.</p>
        <div class="dash-grid2"><div class="dash-card"><h3>Colleges</h3>${barList(Object.entries(colleges).sort((a, b) => b[1] - a[1]).slice(0, 10))}</div></div>
        <div class="dash-tools">
          <input type="search" id="mem-q" class="dash-search" placeholder="Search name, college or place" aria-label="Search students">
          <button type="button" class="btn btn--small" id="mem-csv"${d.members.length ? "" : " disabled"}>${icon.download}Download list (CSV)</button>
        </div>
        <div id="mem-list">${membersTable(d.members, "")}</div>
      </section>

      <section class="section" aria-labelledby="h-recent">
        <h2 id="h-recent">Latest visits</h2>
        ${d.recent.length ? `<ol class="dash-recent">${d.recent.slice(0, 50).map((r) => `<li>
          <span class="dash-recent__when">${esc(ago(r.t))}</span>
          <span class="dash-recent__who">${esc(r.who || `Visitor ${r.id}`)}${r.visit > 1 ? ` · visit ${fmtN(r.visit)}` : " · first visit"}</span>
          <span class="dash-recent__what">${esc([r.page, r.place, r.device, r.ref].filter(Boolean).join(" · "))}</span></li>`).join("")}</ol>`
          : '<p class="empty">No visits counted yet.</p>'}
      </section>
      ${controlsHtml(d.controls)}`;
    const q = document.getElementById("mem-q");
    q.addEventListener("input", () => { document.getElementById("mem-list").innerHTML = membersTable(d.members, q.value); });
    document.getElementById("mem-csv").addEventListener("click", () => membersCsv(d.members));
    wireControls(box);
  }

  function controlsHtml(ctl) {
    const off = hiddenList();
    return `<section class="section" aria-labelledby="h-ctl">
      <h2 id="h-ctl">Site controls</h2>
      <form class="dash-notice" id="notice-form">
        <label for="notice-text"><strong>Notice for everyone</strong> (a line at the top of every page; empty removes it)</label>
        <div class="dash-tools"><input id="notice-text" class="dash-search" maxlength="200" value="${esc(ctl?.notice || "")}" placeholder="e.g. HRM answers updated. Exam on Monday!">
          <button type="submit" class="btn btn--small btn--primary">Save notice</button></div>
      </form>
      <h3 class="dash-sub">Hidden from classmates</h3>
      <p class="section__hint">Inside a subject, every paper has <strong>Hide from the site</strong>. Changes reach everyone within about a minute.</p>
      ${off.length ? `<div class="qlist">${off.map((x) => `<div class="qrow">
          <div><h3>${esc(x.title)}</h3><p class="paper__meta"><span>${esc(x.subject)}</span><span>${esc(x.kind)}</span></p></div>
          <div class="actions"><button type="button" class="btn btn--small" data-admin="show" data-key="${esc(x.key)}">${icon.eye}Show on the site</button></div>
        </div>`).join("")}</div>` : '<p class="empty">Nothing is hidden. Every paper is visible to classmates.</p>'}
    </section>`;
  }

  function wireControls(box) {
    const f = box.querySelector("#notice-form");
    if (!f) return;
    f.addEventListener("submit", async (e) => {
      e.preventDefault();
      const text = f.querySelector("#notice-text").value;
      try {
        const r = await adminCall({ action: "notice", text });
        siteCtl = { ...siteCtl, notice: r.notice };
        drawNotice(r.notice);
        toast(r.notice ? "Notice saved. Everyone sees it within a minute." : "Notice removed.", false);
      } catch (err) { toast(err.message, false); }
    });
  }

  // ---- Live site settings from the dashboard (api/site.mjs): hide/show on top of site/hidden.json, and the notice.
  let siteCtl = { hide: [], show: [], notice: "" };
  let builtHidden = [];
  function applyHidden() {
    const next = new Set(builtHidden);
    siteCtl.hide.forEach((k) => next.add(k));
    siteCtl.show.forEach((k) => next.delete(k));
    takeHidden([...next]);
  }
  function drawNotice(text) {
    let bar = document.getElementById("site-notice");
    if (!text) { if (bar) bar.remove(); return; }
    if (!bar) {
      bar = document.createElement("p");
      bar.id = "site-notice";
      bar.className = "site-notice";
      bar.setAttribute("role", "status");
      view.before(bar);
    }
    bar.textContent = text;
  }
  function loadSiteCtl() {
    if (!/vercel\.app$/.test(location.hostname)) return;
    fetch("api/site").then((r) => (r.ok ? r.json() : null)).then((c) => {
      if (!c) return;
      siteCtl = { hide: c.hide || [], show: c.show || [], notice: c.notice || "" };
      applyHidden();
      drawNotice(siteCtl.notice);
    }).catch(() => {});
  }

  document.addEventListener("click", async (e) => {
    const b = e.target.closest("[data-admin]");
    if (!b || !admin || b.disabled) return;
    const act = b.dataset.admin;
    if (act === "remove-upload" && !window.confirm("Remove this paper from Just landed? Its photos are deleted for good.")) return;
    b.disabled = true;
    try {
      await adminCall({ action: act, id: b.dataset.id, key: b.dataset.key, title: b.dataset.title });
      if (act === "remove-upload") {
        landed = landed.filter((u) => u.id !== b.dataset.id);
        renderLanded();
        toast("Removed from Just landed.", false);
      } else {
        if (act === "hide") hidden.add(b.dataset.key); else hidden.delete(b.dataset.key);
        const k = b.dataset.key, [on, off] = act === "hide" ? ["hide", "show"] : ["show", "hide"];
        siteCtl = { ...siteCtl, [on]: [...new Set([...siteCtl[on], k])], [off]: siteCtl[off].filter((x) => x !== k) };
        try { localStorage.setItem("hidden-items", JSON.stringify([...hidden])); } catch { /* private mode */ }
        redraw();
        toast(act === "hide" ? "Hidden. Classmates no longer see it." : "Back on the site for everyone.", false);
      }
    } catch (err) {
      b.disabled = false;
      toast(err.message, false);
    }
  });


  // ---- Upload sheet: camera / gallery -> shrink on the phone -> upload page by page
  const sheet = document.getElementById("upload");
  const form = document.getElementById("upload-form");
  const shotsBox = document.getElementById("shots");
  const status = document.getElementById("up-status");
  const send = document.getElementById("up-send");
  const subjectSel = document.getElementById("up-subject");
  const noteInput = document.getElementById("up-note");
  const MAX_PAGES = 8;
  let shots = []; // { blob, url }
  let busy = false;

  function drawShots() {
    shotsBox.innerHTML = shots.length
      ? shots.map((s, i) => `<figure class="shot">
          <img src="${s.url}" alt="Page ${i + 1}">
          <figcaption>Page ${i + 1}</figcaption>
          <button type="button" class="shot__remove" data-remove="${i}" aria-label="Remove page ${i + 1}">
            <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
          </button></figure>`).join("")
      : '<p class="shots__empty">No pages yet. Take a photo of page 1.</p>';
    document.getElementById("take-label").textContent = shots.length ? `Take page ${shots.length + 1}` : "Take photo";
    send.disabled = busy || !shots.length || !subjectSel.value;
    send.textContent = shots.length ? `Upload ${plural(shots.length, "page")}` : "Upload";
    form.querySelectorAll('input[type="file"]').forEach((i) => { i.disabled = busy || shots.length >= MAX_PAGES; });
  }

  // Phone photos are 3-8 MB; a long side of 2400 px keeps printed text sharp at about 0.5-1.5 MB.
  async function shrink(file) {
    const bmp = await createImageBitmap(file, { imageOrientation: "from-image" });
    const k = Math.min(1, 2400 / Math.max(bmp.width, bmp.height));
    const c = document.createElement("canvas");
    c.width = Math.round(bmp.width * k);
    c.height = Math.round(bmp.height * k);
    c.getContext("2d").drawImage(bmp, 0, 0, c.width, c.height);
    if (bmp.close) bmp.close();
    for (const q of [0.86, 0.78, 0.68]) {
      const blob = await new Promise((res) => c.toBlob(res, "image/jpeg", q));
      if (blob && blob.size < 3_800_000) return blob;
    }
    throw new Error("too large");
  }

  async function addFiles(files) {
    status.textContent = "";
    for (const f of files) {
      if (shots.length >= MAX_PAGES) { status.textContent = `Up to ${MAX_PAGES} pages per paper.`; break; }
      if (!f.type.startsWith("image/")) continue;
      try {
        const blob = await shrink(f);
        shots.push({ blob, url: URL.createObjectURL(blob) });
      } catch { status.textContent = "That photo could not be read. Try taking it again."; }
    }
    drawShots();
  }

  form.querySelectorAll('input[type="file"]').forEach((input) => input.addEventListener("change", () => {
    addFiles([...input.files]);
    input.value = "";
  }));
  shotsBox.addEventListener("click", (e) => {
    const b = e.target.closest("[data-remove]");
    if (!b || busy) return;
    const [gone] = shots.splice(Number(b.dataset.remove), 1);
    URL.revokeObjectURL(gone.url);
    drawShots();
  });
  subjectSel.addEventListener("change", drawShots);

  const newId = () => {
    const ist = new Date(Date.now() + 5.5 * 3600e3).toISOString(); // India time
    const rand = Math.random().toString(36).slice(2, 6).padEnd(4, "0");
    return `${ist.slice(0, 10).replace(/-/g, "")}-${ist.slice(11, 19).replace(/:/g, "")}-${rand}`;
  };

  async function post(url, body, type) {
    const r = await fetch(url, { method: "POST", headers: { "content-type": type }, body });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(d.error || `Upload failed (${r.status}).`);
    return d;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (busy || !shots.length || !subjectSel.value) return;
    busy = true;
    drawShots();
    const id = newId();
    try {
      let first = null;
      for (let i = 0; i < shots.length; i++) {
        status.textContent = `Uploading page ${i + 1} of ${shots.length}…`;
        const r = await post(`${UPLOAD_API}/upload?id=${id}&n=${i + 1}`, shots[i].blob, "image/jpeg");
        if (i === 0) first = r.url;
      }
      ownUploads.add(id);
      status.textContent = "Saving…";
      await post(`${UPLOAD_API}/upload?id=${id}&part=meta`,
        JSON.stringify({ subject: subjectSel.value, pages: shots.length, note: noteInput.value.trim(), first }),
        "application/json");
      shots.forEach((s) => URL.revokeObjectURL(s.url));
      shots = [];
      noteInput.value = "";
      status.textContent = "Uploaded. It is under “Just landed” on the home page.";
      loadLanded();
    } catch (err) {
      status.textContent = `${err.message} Your photos are still here: check the connection and tap Upload again.`;
    } finally {
      busy = false;
      drawShots();
    }
  });

  document.getElementById("fab").hidden = !UPLOADS;
  document.getElementById("fab").addEventListener("click", () => {
    const current = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
    subjectSel.innerHTML = '<option value="">Choose a subject</option>' +
      (data?.subjects || []).map((s) => `<option value="${esc(s.id)}">${esc(s.name)}</option>`).join("") +
      '<option value="other">Other</option>';
    if ((data?.subjects || []).some((s) => s.id === current)) subjectSel.value = current;
    if (!shots.length) status.textContent = "";
    drawShots();
    sheet.showModal();
  });
  sheet.addEventListener("click", (e) => {
    if ((e.target === sheet || e.target.closest("[data-close-upload]")) && !busy) sheet.close();
  });
  sheet.addEventListener("cancel", (e) => { if (busy) e.preventDefault(); });

  // ---- Offline support: service worker, offline note, install button
  const offlineNote = document.getElementById("offline");
  function drawOnline() {
    offlineNote.hidden = navigator.onLine;
    document.body.classList.toggle("is-offline", !navigator.onLine);
    view.querySelectorAll(".saved-tag").forEach((x) => x.remove());
    view.querySelectorAll(".needs-net").forEach((x) => x.classList.remove("needs-net"));
    markSaved();
  }
  // Offline, previews of pages never opened cannot load: hide them instead of showing broken images.
  document.addEventListener("error", (e) => {
    const img = e.target;
    if (img.tagName === "IMG" && img.closest(".thumb") && !navigator.onLine) img.closest(".pages__item").hidden = true;
  }, true);
  window.addEventListener("online", () => { route(); drawOnline(); loadLanded(); });
  window.addEventListener("offline", drawOnline);
  drawOnline();

  function keepList(d) {
    // Every file link in the current list; the service worker deletes saved copies of older versions.
    const urls = [];
    [...d.subjects, ...d.earlier].forEach((s) => {
      s.solved.forEach((p) => p.versions.forEach((v) => { urls.push(v.pdf); v.images.forEach((i) => urls.push(i.full, i.thumb)); }));
      s.questions.forEach((q) => { if (q.pdf) urls.push(q.pdf); (q.photos || []).forEach((f) => { if (typeof f === "string") urls.push(f); else urls.push(f.full, f.thumb, f.view); }); });
    });
    (d.courses || []).forEach((c) => {
      c.videos.forEach((v) => urls.push(v.src));
      c.guide.forEach((v) => { urls.push(v.pdf); v.images.forEach((i) => urls.push(i.full, i.thumb)); });
    });
    return urls.filter(Boolean);
  }
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("sw.js").catch(() => {});
  }

  const installBtn = document.getElementById("install");
  const standalone = matchMedia("(display-mode: standalone)").matches || navigator.standalone === true;
  const iOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  let installEvent = null;
  window.addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); installEvent = e; installBtn.hidden = false; });
  window.addEventListener("appinstalled", () => { installBtn.hidden = true; installEvent = null; });
  if (iOS && !standalone) installBtn.hidden = false;
  installBtn.addEventListener("click", () => {
    if (installEvent) { installEvent.prompt(); installEvent.userChoice.finally(() => { installEvent = null; installBtn.hidden = true; }); return; }
    toast("On iPhone: tap the Share button in Safari, then \u201cAdd to Home Screen\u201d. The site then opens like an app, also without internet.", false);
  });

  // ---- "Who's studying today?" card (his request, 3 Dec 2026): a classmate's name, course and college, kept on this
  // device and sent to the owner's Discord (api/visit.mjs). Asked once per device; "Not now" asks again next visit.
  // Not shown on #/admin or #/no-alerts, nor to test browsers and bots (navigator.webdriver, headless Chrome).
  const COURSES = ["B.Com", "BBA"];
  const tidy = (t, n) => [...String(t ?? "").replace(/\s+/g, " ").trim()].slice(0, n).join("").trim();
  const isName = (t) => [...t].length >= 2 && /\p{L}/u.test(t);
  const keyOf = (s) => JSON.stringify([s.name, s.course, s.college || ""]);
  const me = {
    get() {
      try {
        const s = JSON.parse(localStorage.getItem("student") || "null");
        return s && typeof s.name === "string" && isName(s.name) && COURSES.includes(s.course) ? s : null;
      } catch { return null; }
    },
    set(s) { try { localStorage.setItem("student", JSON.stringify(s)); } catch { /* private mode: asked again next visit */ } },
  };
  const firstName = (s) => s.name.split(" ")[0];
  const initial = (t) => (window.Intl?.Segmenter ? [...new Intl.Segmenter().segment(t)][0]?.segment : [...t][0]) || "";
  const robot = () => navigator.webdriver || /HeadlessChrome|Lighthouse|PhantomJS|[a-z]bot\/|crawler|spider|facebookexternalhit|TelegramBot/i.test(navigator.userAgent);
  const hashId = () => decodeURIComponent(location.hash.replace(/^#\/?/, ""));
  const openedAt = hashId();  // #/no-alerts turns itself into #/ before the card is considered

  // "Hi, Asha" on the home page; tapping it reopens the card to change the details.
  function helloChip() {
    const s = me.get();
    if (!s) return '<span id="hello" hidden></span>';
    const n = firstName(s);
    return `<button type="button" class="hello" id="hello" aria-label="Hi, ${esc(n)}. Change your details" title="Change your details">
      <span class="hello__dot" aria-hidden="true">${esc(initial(n).toLocaleUpperCase())}</span>
      <span class="hello__text" aria-hidden="true">Hi, ${esc(n)}</span>${icon.edit}</button>`;
  }
  const drawHello = () => { const el = document.getElementById("hello"); if (el) el.outerHTML = helloChip(); };
  view.addEventListener("click", (e) => { if (e.target.closest("#hello")) openCard(true); });

  const card = document.getElementById("namecard");
  const ncForm = document.getElementById("nc-form");
  const ncName = document.getElementById("nc-name");
  const ncCollege = document.getElementById("nc-college");
  const ncGo = document.getElementById("nc-go");
  const ncLater = document.getElementById("nc-later");
  let editing = false;

  const typedIn = () => ({
    name: tidy(ncName.value, 40),
    course: ncForm.querySelector('input[name="course"]:checked')?.value || "",
    college: tidy(ncCollege.value, 60),
  });
  const valid = (s) => isName(s.name) && COURSES.includes(s.course);
  const checkCard = () => { ncGo.disabled = !valid(typedIn()); };
  ncForm.addEventListener("input", checkCard);
  ncForm.addEventListener("change", checkCard);

  function openCard(edit) {
    if (card.open || viewer.open || sheet.open) return;
    editing = edit;
    const s = me.get();
    ncName.value = s?.name || "";
    ncCollege.value = s?.college || "";
    ncForm.querySelectorAll('input[name="course"]').forEach((r) => { r.checked = r.value === s?.course; });
    document.getElementById("nc-title").textContent = edit ? "Your details" : "Welcome! Who's studying today?";
    ncGo.textContent = edit ? "Save" : "Continue";
    ncLater.textContent = edit ? "Cancel" : "Not now";
    checkCard();
    card.showModal();
  }

  // "Not now" (or Esc, or a tap outside the card): asked again on the next visit, not in this browser session.
  const notNow = () => { if (!editing) try { sessionStorage.setItem("student-later", "1"); } catch { /* asked again on reload */ } };
  ncLater.addEventListener("click", () => { notNow(); card.close(); });
  card.addEventListener("cancel", notNow);
  card.addEventListener("click", (e) => { if (e.target === card) { notNow(); card.close(); } });

  ncForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const s = typedIn();
    if (!valid(s)) { checkCard(); return; }
    const old = me.get();
    me.set({ ...s, told: old?.told || "" });
    card.close();
    drawHello();
    toast(old ? "Your details are saved." : `Thanks, ${firstName(s)}! Happy studying.`, false);
    sendHello();
  });

  function askWho() {
    const skip = () => [openedAt, hashId()].some((h) => h === "admin" || h === "no-alerts") || robot() || me.get();
    if (skip()) return;
    try { if (sessionStorage.getItem("student-later")) return; } catch { /* no session storage: ask */ }
    setTimeout(() => { if (!skip()) openCard(false); }, 600);  // the page shows first
  }

  // ---- Visit alerts to the owner's Discord (api/visit.mjs, his request 2 Dec 2026): one per browser session, plus a
  // "New student" message when the card is filled in. The browser sends what it knows about the device; the place
  // comes from Vercel on the server. Test browsers (navigator.webdriver), muted devices (#/no-alerts) and the GitHub
  // Pages copy (no server there) send nothing. The card itself works everywhere.
  const canReport = () => {
    try { return /vercel\.app$/.test(location.hostname) && !navigator.webdriver && !localStorage.getItem("visit-mute"); }
    catch { return false; }
  };
  function visitorId() {
    let visitor = localStorage.getItem("visitor");
    if (!visitor) { visitor = Math.random().toString(36).slice(2, 8); localStorage.setItem("visitor", visitor); }
    return visitor;
  }
  async function device() {
    let hints = null;
    if (navigator.userAgentData?.getHighEntropyValues) {
      hints = await navigator.userAgentData.getHighEntropyValues(["model", "platformVersion"]).catch(() => null);
    }
    return {
      hints: hints && { model: hints.model, platformVersion: hints.platformVersion },
      page: hashId(), title: document.title.split(" · ")[0],
      ref: document.referrer, screen: `${screen.width}×${screen.height}`, lang: navigator.language,
      net: navigator.connection?.effectiveType || "", app: standalone,
    };
  }
  const report = (body) => fetch("api/visit", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body), keepalive: true });

  // Popular content for the dashboard: each paper, PDF, video and page counted once per browser session, sent in
  // small batches. Only a label goes (e.g. "HRM · Q.P. 54323 · Answers"), with the same random visitor id.
  let hitQueue = [], hitTimer = 0;
  function track(t, label) {
    try {
      if (!canReport() || admin || !label) return;
      const k = `hit:${t}:${label}`;
      if (sessionStorage.getItem(k)) return;
      sessionStorage.setItem(k, "1");
    } catch { return; }
    hitQueue.push({ t, label: String(label).slice(0, 100) });
    clearTimeout(hitTimer);
    hitTimer = setTimeout(flushHits, hitQueue.length >= 10 ? 0 : 1500);
  }
  function flushHits() {
    while (hitQueue.length) report({ kind: "hit", visitor: visitorId(), hits: hitQueue.splice(0, 10) }).catch(() => {});
  }
  window.addEventListener("pagehide", flushHits);
  const pageName = () => (view.querySelector("h1")?.textContent || "").trim();
  view.addEventListener("click", (e) => {
    const b = e.target.closest("[data-pick]");
    if (!b || b.classList.contains("is-on")) return;  // runs before the toggle: is-on means it is being closed
    const item = b.closest("details.item");
    track("paper", `${pageName()} · ${item.querySelector(".item__title").textContent} · ${b.dataset.pick === "answers" ? "Answers" : "Question paper"}`);
  }, true);
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href*=".pdf"]');
    if (a) track("pdf", fileName(a.getAttribute("href")));
  });
  document.addEventListener("play", (e) => {
    const lesson = e.target.closest?.("details.lesson");
    if (lesson) track("video", `${pageName()} · ${lesson.querySelector(".lesson__title").firstChild.textContent}`);
  }, true);

  async function sendVisit() {
    try {
      if (!canReport() || sessionStorage.getItem("visit-sent")) return;
      sessionStorage.setItem("visit-sent", "1");
      const visits = Number(localStorage.getItem("visits") || 0) + 1;
      localStorage.setItem("visits", String(visits));
      const s = me.get();
      const who = s ? { name: s.name, course: s.course, college: s.college || "" } : {};
      report({ visitor: visitorId(), visits, ...who, ...(await device()) }).catch(() => {});
    } catch { /* private mode or blocked storage: no alert */ }
  }

  // Sent once for each new set of details ("told" remembers what the owner was last sent). If the phone was
  // offline, or the card was filled in on the GitHub Pages copy, it goes on the next visit to bcom3.
  let helloBusy = false;
  async function sendHello() {
    const s = me.get();
    if (!s || helloBusy || !canReport() || s.told === keyOf(s)) return;
    helloBusy = true;
    const key = keyOf(s);
    try {
      await report({
        kind: "hello", update: Boolean(s.told), visitor: visitorId(), visits: Number(localStorage.getItem("visits")) || 1,
        name: s.name, course: s.course, college: s.college || "", ...(await device()),
      });
      const now = me.get();
      if (now && keyOf(now) === key) me.set({ ...now, told: key });
    } catch { /* offline: sent on the next visit */ }
    helloBusy = false;
    const now = me.get();
    if (now && keyOf(now) !== key && keyOf(now) !== now.told) sendHello();  // changed again while this was sending
  }

  window.addEventListener("hashchange", route);
  fetch("site/catalog.json", { cache: "no-cache" })
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((d) => {
      data = d;
      if (!UPLOADS && Array.isArray(d.hidden)) {
        builtHidden = d.hidden;
        hidden = new Set(d.hidden);
        try { localStorage.setItem("hidden-items", JSON.stringify(d.hidden)); } catch { /* private mode */ }
      }
      document.getElementById("built").textContent = `Last updated ${d.built}`;
      if ("serviceWorker" in navigator) {
        navigator.serviceWorker.ready.then((reg) => reg.active && reg.active.postMessage({ type: "keep", urls: keepList(d) })).catch(() => {});
      }
      route();
      if (!UPLOADS) loadSiteCtl();
      askWho();
      sendVisit();
      sendHello();
      if (location.hash.replace(/^#\/?/, "")) loadLanded();
      if (admin) adminCall({ action: "check" }).catch(() => {});
    })
    .catch(() => {
      view.innerHTML = '<p class="notice">The list of papers could not be loaded. Check your connection and refresh. The files are also on <a href="https://github.com/abuzar310/exam-paper/tree/main/papers">GitHub</a>.</p>';
    });
})();
