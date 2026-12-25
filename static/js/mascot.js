/* ==========================================================================
   CLARUS - mascot.js
   Interactive Clu mascot: cursor-following eyes, blinking, input focus, CTA hover.
   ========================================================================== */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var coarsePointer = window.matchMedia("(pointer: coarse)").matches;

  var mascots = document.querySelectorAll("[data-mascot]");
  if (!mascots.length) return;

  // Eye centres in SVG user units.
  var EYES = [
    { pupil: null, cx: 94, cy: 128 },
    { pupil: null, cx: 146, cy: 128 }
  ];

  var MAX_OFFSET = 5; // max pupil travel in SVG units
  var focusTarget = null; // {x,y} in page coords or null

  function setupMascot(mascot) {
    var svg = mascot.querySelector("svg");
    if (!svg) return;
    var pupils = svg.querySelectorAll(".clu-pupil");
    if (pupils.length < 2) return;

    EYES[0].pupil = pupils[0];
    EYES[1].pupil = pupils[1];

    // Blinking
    if (!reduceMotion) {
      scheduleBlink(mascot);
    }

    // CTA hover reaction
    document.querySelectorAll(".btn-primary, .hero__primary").forEach(function (btn) {
      btn.addEventListener("mouseenter", function () {
        mascot.classList.add("is-excited");
      });
      btn.addEventListener("mouseleave", function () {
        mascot.classList.remove("is-excited");
      });
    });

    return { mascot: mascot, svg: svg };
  }

  var setups = [];
  mascots.forEach(function (m) {
    var s = setupMascot(m);
    if (s) setups.push(s);
  });

  function toSvgPoint(svg, clientX, clientY) {
    var rect = svg.getBoundingClientRect();
    var vb = svg.viewBox.baseVal;
    var scaleX = vb.width / rect.width;
    var scaleY = vb.height / rect.height;
    return {
      x: (clientX - rect.left) * scaleX + vb.x,
      y: (clientY - rect.top) * scaleY + vb.y
    };
  }

  function updateEyes(clientX, clientY) {
    if (reduceMotion || coarsePointer) return;
    setups.forEach(function (s) {
      var pt = focusTarget
        ? toSvgPoint(s.svg, focusTarget.x, focusTarget.y)
        : toSvgPoint(s.svg, clientX, clientY);
      EYES.forEach(function (eye) {
        if (!eye.pupil) return;
        var dx = pt.x - eye.cx;
        var dy = pt.y - eye.cy;
        var dist = Math.sqrt(dx * dx + dy * dy);
        var scale = dist > 0 ? Math.min(MAX_OFFSET, dist) / dist : 0;
        var mx = dx * scale;
        var my = dy * scale;
        eye.pupil.setAttribute("transform", "translate(" + mx.toFixed(2) + " " + my.toFixed(2) + ")");
      });
    });
  }

  if (!reduceMotion && !coarsePointer) {
    window.addEventListener("mousemove", function (e) {
      updateEyes(e.clientX, e.clientY);
    }, { passive: true });

    // Input focus: eyes look toward the focused field.
    document.addEventListener("focusin", function (e) {
      var t = e.target;
      if (t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.tagName === "SELECT")) {
        var r = t.getBoundingClientRect();
        focusTarget = { x: r.left + r.width / 2, y: r.top + r.height / 2 };
        updateEyes(focusTarget.x, focusTarget.y);
      }
    });
    document.addEventListener("focusout", function () {
      focusTarget = null;
    });
  }

  // Resting position on load
  updateEyes(window.innerWidth / 2, window.innerHeight / 3);

  function scheduleBlink(mascot) {
    var next = 2500 + Math.random() * 2500;
    setTimeout(function () {
      mascot.classList.add("is-blinking");
      setTimeout(function () {
        mascot.classList.remove("is-blinking");
      }, 140);
      scheduleBlink(mascot);
    }, next);
  }
})();