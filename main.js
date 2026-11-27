/* THE SCAT DANCE — interactions */
(function () {
  "use strict";

  /* ---------- 모바일 메뉴 ---------- */
  var burger = document.getElementById("burger");
  var nav = document.getElementById("nav");

  function closeNav() {
    if (!nav || !burger) return;
    nav.classList.remove("open");
    burger.setAttribute("aria-expanded", "false");
    burger.setAttribute("aria-label", "메뉴 열기");
    document.body.style.overflow = "";
  }

  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      burger.setAttribute("aria-label", open ? "메뉴 닫기" : "메뉴 열기");
      document.body.style.overflow = open ? "hidden" : "";
    });

    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeNav();
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeNav();
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 960) closeNav();
    });
  }

  /* ---------- 스크롤 등장 ---------- */
  var prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var targets = document.querySelectorAll(
    ".sec-head, .pcard, .f3 article, .feature-lead, .bcard, .mixlist li, .mixcta, .dir-txt, .dir-photo, .steps li, .info, .callcard, .faq details"
  );

  if (!prefersReduced && "IntersectionObserver" in window) {
    targets.forEach(function (el, i) {
      el.classList.add("reveal");
      el.style.transitionDelay = Math.min(i % 6, 5) * 60 + "ms";
    });

    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );

    targets.forEach(function (el) { io.observe(el); });
  }

  /* ---------- FAQ: 한 번에 하나만 열기 ---------- */
  var faqs = document.querySelectorAll(".faq details");
  faqs.forEach(function (d) {
    d.addEventListener("toggle", function () {
      if (!d.open) return;
      faqs.forEach(function (other) {
        if (other !== d) other.open = false;
      });
    });
  });

  /* ---------- 연도 ---------- */
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();

  /* ---------- 스크롤 시 헤더 그림자 ---------- */
  var head = document.querySelector(".site-head");
  if (head) {
    var onScroll = function () {
      head.style.borderBottomColor = window.scrollY > 10
        ? "rgba(255,255,255,.14)"
        : "rgba(255,255,255,.08)";
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }
})();
