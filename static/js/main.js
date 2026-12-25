/* ==========================================================================
   CLARUS - main.js
   Shared page behaviour. Page-specific scripts belong in later phase files.
   ========================================================================== */
(function () {
  "use strict";

  // Marks that JavaScript is available. CSS may use html.js for JS-only styles.
  document.documentElement.classList.add("js");

  // Keep the footer copyright year current.
  document.querySelectorAll("[data-current-year]").forEach(function (element) {
    element.textContent = String(new Date().getFullYear());
  });
})();
