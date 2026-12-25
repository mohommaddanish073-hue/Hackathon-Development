/* ==========================================================================
   CLARUS - request_form.js
   Live character counters and safe submit feedback for Phase 7 input form.
   ========================================================================== */

document.addEventListener("DOMContentLoaded", function () {
  var bindCounter = function (textareaId, countId, minLen, maxLen) {
    var textarea = document.getElementById(textareaId);
    var counter = document.getElementById(countId);
    if (!textarea || !counter) {
      return;
    }

    var update = function () {
      var len = textarea.value.length;
      var trimmedLen = textarea.value.trim().length;
      counter.textContent = len + " / " + maxLen + " characters";

      counter.classList.remove("text-danger", "text-warning", "text-success");
      if (len > maxLen) {
        counter.classList.add("text-danger");
      } else if (minLen > 0 && trimmedLen > 0 && trimmedLen < minLen) {
        counter.classList.add("text-warning");
      } else if (minLen > 0 && trimmedLen >= minLen) {
        counter.classList.add("text-success");
      }
    };

    textarea.addEventListener("input", update);
    update();
  };

  var requestEl = document.getElementById("id_original_text");
  if (requestEl) {
    var minReq = parseInt(requestEl.getAttribute("data-min-length") || "20", 10);
    var maxReq = parseInt(requestEl.getAttribute("data-max-length") || "10000", 10);
    bindCounter("id_original_text", "original-text-count", minReq, maxReq);
  }

  var contextEl = document.getElementById("id_additional_context");
  if (contextEl) {
    var maxCtx = parseInt(contextEl.getAttribute("data-max-length") || "3000", 10);
    bindCounter("id_additional_context", "additional-context-count", 0, maxCtx);
  }

  var form = document.querySelector("[data-request-form]");
  if (form) {
    form.addEventListener("submit", function (event) {
      var submitter = event.submitter;
      if (submitter && submitter.getAttribute("data-loading-text")) {
        submitter.setAttribute("data-original-text", submitter.textContent);
        submitter.disabled = true;
        submitter.textContent = submitter.getAttribute("data-loading-text");
      }
    });
  }
});
