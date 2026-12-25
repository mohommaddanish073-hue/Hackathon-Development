/* ==========================================================================
   CLARUS - animations.js
   Scroll-reveal foundation for elements marked with data-reveal.
   Mascot and hero animations arrive in later UI phases.

   Accessibility: if the visitor prefers reduced motion, or the browser has
   no IntersectionObserver, this script does nothing and the content stays
   visible (no hidden elements).
   ========================================================================== */
(function () {
  "use strict";

  var items = document.querySelectorAll("[data-reveal]");
  if (!items.length) {
    return;
  }

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion || !("IntersectionObserver" in window)) {
    return;
  }

  document.documentElement.classList.add("has-reveal");

  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15, rootMargin: "0px 0px -40px 0px" }
  );

  items.forEach(function (item) {
    observer.observe(item);
  });
})();
