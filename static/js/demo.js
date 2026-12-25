/* ==========================================================================
   CLARUS - demo.js
   Interactive frontend demo using predefined sample data only.
   ========================================================================== */
(function () {
  "use strict";

  var DATA = {
    confirmed: ["E-commerce website", "Clothing business", "Payment functionality"],
    unclear: ["Modern design", "Specific payment methods", "ASAP deadline"],
    missing: ["Number of pages", "Required content and images", "Exact delivery date"]
  };

  document.querySelectorAll("[data-demo]").forEach(function (panel) {
    var analyseBtn = panel.querySelector("[data-demo-analyse]");
    var resetBtn = panel.querySelector("[data-demo-reset]");
    var loading = panel.querySelector("[data-demo-loading]");
    var results = panel.querySelector("[data-demo-results]");
    var confirmedList = panel.querySelector("[data-demo-confirmed]");
    var unclearList = panel.querySelector("[data-demo-unclear]");
    var missingList = panel.querySelector("[data-demo-missing]");

    function fill(list, items) {
      list.innerHTML = "";
      items.forEach(function (item) {
        var li = document.createElement("li");
        li.textContent = item;
        list.appendChild(li);
      });
    }

    function showLoading() {
      if (loading) loading.hidden = false;
      if (results) results.hidden = true;
      if (analyseBtn) analyseBtn.disabled = true;
    }

    function showResults() {
      if (loading) loading.hidden = true;
      if (results) {
        results.hidden = false;
        results.classList.add("is-visible");
      }
      fill(confirmedList, DATA.confirmed);
      fill(unclearList, DATA.unclear);
      fill(missingList, DATA.missing);
      if (analyseBtn) analyseBtn.hidden = true;
      if (resetBtn) resetBtn.hidden = false;
    }

    function reset() {
      if (loading) loading.hidden = true;
      if (results) {
        results.hidden = true;
        results.classList.remove("is-visible");
      }
      if (analyseBtn) {
        analyseBtn.hidden = false;
        analyseBtn.disabled = false;
      }
      if (resetBtn) resetBtn.hidden = true;
    }

    if (analyseBtn) {
      analyseBtn.addEventListener("click", function () {
        showLoading();
        setTimeout(showResults, 1400);
      });
    }

    if (resetBtn) {
      resetBtn.addEventListener("click", reset);
    }
  });
})();