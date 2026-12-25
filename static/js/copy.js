(function () {
  "use strict";

  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
    } finally {
      document.body.removeChild(ta);
    }
  }

  async function copyText(text, btn) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
      } else {
        fallbackCopy(text);
      }
      if (btn) {
        var original = btn.innerHTML;
        btn.innerHTML = '<i class="bi bi-check2" aria-hidden="true"></i> Copied';
        setTimeout(function () { btn.innerHTML = original; }, 1500);
      }
    } catch (e) {
      if (btn) {
        btn.innerHTML = '<i class="bi bi-x" aria-hidden="true"></i> Failed';
        setTimeout(function () { btn.innerHTML = btn.getAttribute("data-original") || btn.innerHTML; }, 1500);
      }
    }
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-copy-target]");
    if (!btn) return;
    var target = document.getElementById(btn.getAttribute("data-copy-target"));
    if (!target) return;
    copyText(target.innerText, btn);
  });

  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-copy-text]");
    if (!btn) return;
    copyText(btn.getAttribute("data-copy-text"), btn);
  });
})();