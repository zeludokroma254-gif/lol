(function () {
  "use strict";

  /* ---------------------------------------------------------------------
     1. Cursor-following shine on [data-liquid] elements
  --------------------------------------------------------------------- */
  let raf = null;
  let lastEvent = null;
  let activeEl = null;

  function clearActive() {
    if (!activeEl) return;
    const s = activeEl.querySelector("[class~='shine'], .shine");
    if (s) s.style.opacity = "0";
    activeEl = null;
  }

  function onMove(e) {
    lastEvent = e;
    if (raf) return;
    raf = requestAnimationFrame(() => {
      raf = null;
      const el = document.elementFromPoint(lastEvent.clientX, lastEvent.clientY);
      const target = el && el.closest ? el.closest("[data-liquid]") : null;
      if (activeEl && activeEl !== target) clearActive();
      if (!target) return;
      activeEl = target;
      const shine = target.querySelector(".shine");
      if (!shine) return;
      const r = target.getBoundingClientRect();
      const x = lastEvent.clientX - r.left;
      const y = lastEvent.clientY - r.top;
      const rad = Math.max(r.height * 1.5, 64);
      shine.style.background =
        "radial-gradient(circle " + rad + "px at " + x + "px " + y + "px, rgba(255,255,255,0.10), rgba(255,185,135,0.07) 48%, rgba(255,255,255,0) 76%)";
      shine.style.opacity = "1";
    });
  }

  window.addEventListener("mousemove", onMove);
  window.addEventListener("mouseout", clearActive);

  /* ---------------------------------------------------------------------
     2. Scroll reveal
  --------------------------------------------------------------------- */
  function initReveal() {
    const nodes = [];
    document.querySelectorAll("#why, #process, #pricing, #faq, #cta").forEach((sec) => {
      Array.from(sec.children).forEach((ch) => {
        const cs = getComputedStyle(ch);
        const isGroup = cs.display === "grid" || cs.flexDirection === "column";
        if (isGroup) {
          Array.from(ch.children).forEach((c, i) => nodes.push([c, i]));
        } else {
          nodes.push([ch, 0]);
        }
      });
    });

    const vh = window.innerHeight;
    const hidden = [];

    nodes.forEach(([el, i]) => {
      if (!el || !el.getBoundingClientRect) return;
      if (el.getBoundingClientRect().top < vh * 0.88) return;
      const floats = /lwWobble/.test(getComputedStyle(el).animationName || "");
      el.classList.add("reveal", "reveal--hidden");
      if (!floats) el.classList.add("reveal--slide");
      el.style.transitionDelay = i * 0.07 + "s";
      el.dataset.lwFloats = floats ? "1" : "0";
      hidden.push(el);
    });

    if (!hidden.length) return;

    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const el = entry.target;
          el.classList.remove("reveal--hidden");
          io.unobserve(el);
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }
    );

    hidden.forEach((el) => io.observe(el));
  }

  /* ---------------------------------------------------------------------
     3. FAQ accordion (single-open)
  --------------------------------------------------------------------- */
  function initFaq() {
    const list = document.getElementById("faq-list");
    if (!list) return;
    const items = Array.from(list.querySelectorAll(".faq-item"));

    items.forEach((item) => {
      item.addEventListener("click", () => {
        const isOpen = item.classList.contains("is-open");

        items.forEach((other) => {
          other.classList.remove("is-open");
          const toggle = other.querySelector(".faq-toggle");
          const answer = other.querySelector(".faq-answer");
          if (toggle) toggle.textContent = "+";
          if (answer) answer.hidden = true;
        });

        if (!isOpen) {
          item.classList.add("is-open");
          const toggle = item.querySelector(".faq-toggle");
          const answer = item.querySelector(".faq-answer");
          if (toggle) toggle.textContent = "−";
          if (answer) answer.hidden = false;
        }
      });
    });
  }

  /* ---------------------------------------------------------------------
     Init
  --------------------------------------------------------------------- */
  document.addEventListener("DOMContentLoaded", () => {
    initFaq();
    requestAnimationFrame(initReveal);
  });
})();
