// Plakar Academy: progress, copy buttons, knowledge checks, theme, menus.
// Progress lives in localStorage only. Every access is guarded: storage can be
// disabled, full, or throw in private modes, and the page must work without it.
(function () {
  "use strict";

  var doc = document.documentElement;
  var t = document.body.dataset;
  var PREFIX = "academy:";

  function load(key) {
    try {
      var v = localStorage.getItem(PREFIX + key);
      return v ? JSON.parse(v) : null;
    } catch (e) {
      return null;
    }
  }

  function save(key, value) {
    try {
      if (value === null) localStorage.removeItem(PREFIX + key);
      else localStorage.setItem(PREFIX + key, JSON.stringify(value));
    } catch (e) {}
  }

  // A course version's progress: { "<lesson slug>": "<ISO date>" }.
  function getDone(course) {
    return load("progress:" + course) || {};
  }

  function setDone(course, lesson, done) {
    var p = getDone(course);
    if (done) p[lesson] = new Date().toISOString();
    else delete p[lesson];
    save("progress:" + course, p);
    return p;
  }

  // Theme
  document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var dark = !doc.classList.contains("dark");
      doc.classList.toggle("dark", dark);
      try {
        localStorage.setItem("appearance", dark ? "dark" : "light");
      } catch (e) {}
    });
  });

  // Menus
  function toggler(btnSel, targetSel) {
    var btn = document.querySelector(btnSel);
    var target = document.querySelector(targetSel);
    if (!btn || !target) return;
    btn.addEventListener("click", function () {
      var open = target.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  toggler("[data-menu-toggle]", "#site-nav");
  toggler("[data-side-toggle]", "#lesson-side");

  document.addEventListener("click", function (e) {
    document.querySelectorAll("details.lang-switch[open]").forEach(function (d) {
      if (!d.contains(e.target)) d.removeAttribute("open");
    });
  });

  // Copy buttons on code blocks. Shell blocks copy only the "$ " lines,
  // without the prompt; other blocks copy everything.
  document.querySelectorAll(".highlight").forEach(function (block) {
    var code = block.querySelector("code");
    if (!code) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy-btn";
    btn.textContent = t.tCopy;
    btn.addEventListener("click", function () {
      var text = code.innerText.replace(/\n$/, "");
      var lines = text.split("\n");
      var cmds = lines.filter(function (l) {
        return /^\$ /.test(l);
      });
      if (cmds.length) {
        text = cmds
          .map(function (l) {
            return l.replace(/^\$ /, "");
          })
          .join("\n");
      }
      var done = function () {
        btn.textContent = t.tCopied;
        btn.classList.add("done");
        setTimeout(function () {
          btn.textContent = t.tCopy;
          btn.classList.remove("done");
        }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () {});
      }
    });
    block.appendChild(btn);
  });

  // Progress display: course pages, sidebars, progress bars.
  function paint(course) {
    var p = getDone(course);
    document.querySelectorAll('[data-course="' + course + '"] [data-lesson]').forEach(function (el) {
      var done = Object.prototype.hasOwnProperty.call(p, el.dataset.lesson);
      el.classList.toggle("is-done", done);
    });
    document.querySelectorAll('[data-progress="' + course + '"]').forEach(function (bar) {
      var total = parseInt(bar.dataset.total, 10) || 0;
      var slugs = (bar.dataset.slugs || "").split(" ");
      var n = slugs.filter(function (s) {
        return s && Object.prototype.hasOwnProperty.call(p, s);
      }).length;
      var fill = bar.querySelector(".progress > span");
      if (fill) fill.style.width = total ? Math.round((100 * n) / total) + "%" : "0";
      var count = bar.querySelector("[data-progress-count]");
      if (count) count.textContent = n + " / " + total;
      var cta = document.querySelector('[data-continue="' + course + '"]');
      if (cta && n > 0) {
        var next = slugs.find(function (s) {
          return s && !Object.prototype.hasOwnProperty.call(p, s);
        });
        var link = next && document.querySelector('[data-course="' + course + '"] [data-lesson="' + next + '"] a, a[data-lesson="' + next + '"]');
        if (link) {
          cta.href = link.getAttribute("href");
          cta.querySelector("[data-label]").textContent = t.tContinue;
        }
      }
    });
    var btn = document.querySelector("[data-complete]");
    if (btn && btn.dataset.course === course) {
      var isDone = Object.prototype.hasOwnProperty.call(p, btn.dataset.complete);
      btn.classList.toggle("is-done", isDone);
      btn.setAttribute("aria-pressed", isDone ? "true" : "false");
      btn.querySelector("[data-label]").textContent = isDone ? t.tCompleted : t.tMarkComplete;
    }
  }

  var courses = {};
  document.querySelectorAll("[data-course]").forEach(function (el) {
    courses[el.dataset.course] = true;
  });
  Object.keys(courses).forEach(paint);

  var completeBtn = document.querySelector("[data-complete]");
  if (completeBtn) {
    completeBtn.addEventListener("click", function () {
      var c = completeBtn.dataset.course;
      var l = completeBtn.dataset.complete;
      var isDone = Object.prototype.hasOwnProperty.call(getDone(c), l);
      setDone(c, l, !isDone);
      paint(c);
    });
  }

  // Export, import, reset.
  document.querySelectorAll("[data-progress-export]").forEach(function (b) {
    b.addEventListener("click", function () {
      var c = b.dataset.progressExport;
      var blob = new Blob([JSON.stringify({ course: c, progress: getDone(c) }, null, 2)], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "plakar-academy-progress-" + c.replace(/[^a-z0-9]+/gi, "-") + ".json";
      document.body.appendChild(a);
      a.click();
      a.remove();
    });
  });

  document.querySelectorAll("[data-progress-import]").forEach(function (b) {
    b.addEventListener("click", function () {
      var c = b.dataset.progressImport;
      var input = document.createElement("input");
      input.type = "file";
      input.accept = "application/json";
      input.addEventListener("change", function () {
        var f = input.files && input.files[0];
        if (!f) return;
        f.text().then(function (txt) {
          try {
            var data = JSON.parse(txt);
            if (data && data.course === c && data.progress && typeof data.progress === "object") {
              var merged = getDone(c);
              Object.keys(data.progress).forEach(function (k) {
                if (/^[a-z0-9-]+$/.test(k)) merged[k] = String(data.progress[k]);
              });
              save("progress:" + c, merged);
              paint(c);
            }
          } catch (e) {}
        });
      });
      input.click();
    });
  });

  document.querySelectorAll("[data-progress-reset]").forEach(function (b) {
    b.addEventListener("click", function () {
      var c = b.dataset.progressReset;
      if (window.confirm(b.dataset.confirm)) {
        save("progress:" + c, null);
        paint(c);
      }
    });
  });

  // Knowledge checks: answers ship with the page; these are formative.
  document.querySelectorAll("form.quiz").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      form.querySelectorAll("fieldset").forEach(function (fs) {
        var picked = fs.querySelector("input:checked");
        var fb = fs.querySelector(".feedback");
        fb.classList.remove("ok", "ko");
        if (!picked) return;
        var ok = picked.value === fs.dataset.answer;
        fb.classList.add(ok ? "ok" : "ko");
        fb.querySelector("[data-verdict]").textContent = ok ? t.tCorrect : t.tIncorrect;
      });
    });
  });
})();
