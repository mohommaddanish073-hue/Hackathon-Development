/* ==========================================================================
   CLARUS - transform.js
   Requirement transformation animation trigger and replay.
   ========================================================================== */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  document.querySelectorAll("[data-transform]").forEach(function (el) {
    var replay = el.querySelector("[data-transform-replay]");

    function run() {
      el.classList.remove("is-running");
      // Force reflow to restart transitions.
      void el.offsetWidth;
      el.classList.add("is-running");
    }

    if (reduceMotion) {
      el.classList.add("is-running");
      if (replay) replay.style.display = "none";
      return;
    }

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            run();
            io.unobserve(el);
          }
        });
      }, { threshold: 0.3 });
      io.observe(el);
    } else {
      run();
    }

    if (replay) {
      replay.addEventListener("click", run);
    }
  });
})();