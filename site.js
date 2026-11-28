(() => {
  const root = document.documentElement;
  const saved = localStorage.getItem("linda-site-theme");
  const initial = saved || (window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
  root.setAttribute("data-theme", initial);

  const themeBtn = document.getElementById("theme-toggle");
  const sunSvg = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32l1.41-1.41"/></svg>';
  const moonSvg = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3a7 7 0 0 0 9.79 9.79z"/></svg>';
  const syncThemeIcon = () => {
    if (!themeBtn) return;
    const isLight = root.getAttribute("data-theme") === "light";
    themeBtn.innerHTML = isLight ? moonSvg : sunSvg;
    themeBtn.setAttribute("aria-label", isLight ? "Switch to dark theme" : "Switch to light theme");
  };
  syncThemeIcon();
  themeBtn?.addEventListener("click", () => {
    const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
    root.setAttribute("data-theme", next);
    localStorage.setItem("linda-site-theme", next);
    syncThemeIcon();
  });

  // Dropdown menus
  document.querySelectorAll(".dropdown").forEach((dd) => {
    const btn = dd.querySelector(".drop-btn");
    btn?.addEventListener("click", (e) => {
      e.stopPropagation();
      const wasOpen = dd.classList.contains("open");
      document.querySelectorAll(".dropdown.open").forEach((o) => o.classList.remove("open"));
      if (!wasOpen) dd.classList.add("open");
      btn.setAttribute("aria-expanded", String(!wasOpen));
    });
  });
  document.addEventListener("click", () => {
    document.querySelectorAll(".dropdown.open").forEach((o) => {
      o.classList.remove("open");
      o.querySelector(".drop-btn")?.setAttribute("aria-expanded", "false");
    });
  });

  // Mobile drawer
  const burger = document.getElementById("burger-btn");
  const drawer = document.getElementById("mobile-drawer");
  burger?.addEventListener("click", () => {
    const open = drawer?.classList.toggle("open");
    burger.setAttribute("aria-expanded", String(Boolean(open)));
  });

  // Tabs (Pricing, Downloads, Hardware selector, Results)
  document.querySelectorAll("[data-tabs]").forEach((group) => {
    const btns = group.querySelectorAll(".tab-btn");
    const panels = group.querySelectorAll(".tab-panel");
    btns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-tab");
        btns.forEach((b) => b.setAttribute("aria-selected", String(b === btn)));
        panels.forEach((p) => p.classList.toggle("active", p.getAttribute("data-panel") === target));
      });
    });
  });

  // FAQ Accordions
  document.querySelectorAll(".faq-item").forEach((item, idx) => {
    const btn = item.querySelector(".faq-q");
    const ans = item.querySelector(".faq-a");
    if (!btn || !ans) return;
    const ansId = ans.id || `faq-ans-${idx}`;
    ans.id = ansId;
    btn.setAttribute("aria-controls", ansId);
    btn.setAttribute("aria-expanded", String(item.classList.contains("open")));
    btn.addEventListener("click", () => {
      const open = item.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
  });

  // Copy buttons
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const text = btn.getAttribute("data-copy") || "";
      let ok = false;
      try {
        await navigator.clipboard.writeText(text);
        ok = true;
      } catch {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        ok = document.execCommand("copy");
        ta.remove();
      }
      if (ok) {
        const orig = btn.textContent;
        btn.textContent = btn.getAttribute("data-copied") || "Copied";
        setTimeout(() => { btn.textContent = orig; }, 1400);
      }
    });
  });

  // Home inline prototype demo preview
  const sampleBtn = document.getElementById("demo-sample-btn");
  const checkBtn = document.getElementById("demo-check-btn");
  const textarea = document.getElementById("demo-input");
  const resultBox = document.getElementById("demo-result");
  if (sampleBtn && textarea) {
    sampleBtn.addEventListener("click", () => {
      textarea.value = sampleBtn.getAttribute("data-sample") || "";
    });
  }
  if (checkBtn && textarea && resultBox) {
    checkBtn.addEventListener("click", () => {
      const txt = textarea.value.trim();
      if (!txt) {
        resultBox.innerHTML = `<strong>${checkBtn.getAttribute("data-empty") || "Paste a paragraph first."}</strong>`;
        return;
      }
      resultBox.innerHTML = checkBtn.getAttribute("data-preview-msg") || "";
    });
  }

  // EU Opt-in Consent for count.js
  const consentBar = document.getElementById("consent-bar");
  const loadCounter = () => {
    if (document.getElementById("linda-count-script")) return;
    const sc = document.createElement("script");
    sc.id = "linda-count-script";
    sc.src = "count.js";
    sc.defer = true;
    document.head.appendChild(sc);
  };
  let choice = null;
  try { choice = localStorage.getItem("linda-consent"); } catch {}
  if (choice === "all") {
    try { localStorage.removeItem("linda-nocount"); } catch {}
    loadCounter();
  } else if (choice === "necessary") {
    try { localStorage.setItem("linda-nocount", "1"); } catch {}
  } else if (consentBar) {
    consentBar.hidden = false;
  }

  document.getElementById("consent-necessary")?.addEventListener("click", () => {
    try {
      localStorage.setItem("linda-consent", "necessary");
      localStorage.setItem("linda-nocount", "1");
    } catch {}
    if (consentBar) consentBar.hidden = true;
  });

  document.getElementById("consent-allow")?.addEventListener("click", () => {
    try {
      localStorage.setItem("linda-consent", "all");
      localStorage.removeItem("linda-nocount");
    } catch {}
    if (consentBar) consentBar.hidden = true;
    loadCounter();
  });

  document.querySelectorAll("[data-open-consent]").forEach((el) => {
    el.addEventListener("click", () => {
      if (consentBar) consentBar.hidden = false;
    });
  });
})();
