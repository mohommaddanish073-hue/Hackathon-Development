/* ==========================================================================
   CLARUS - hero-animation.js
   Hero story animation and Replay control.
   ========================================================================== */
(function () {
  "use strict";

  var panel = document.querySelector("[data-hero-panel]");
  if (!panel) return;

  var replay = panel.querySelector("[data-hero-replay]");
  var beam = panel.querySelector(".hero__scan-beam");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion && replay) {
    replay.style.display = "none";
  }

  function play() {
    if (!beam) return;
    beam.style.animation = "none";
    // Force reflow so the animation restarts.
    void beam.offsetWidth;
    beam.style.animation = "";
  }

  if (replay) {
    replay.addEventListener("click", play);
  }
})();