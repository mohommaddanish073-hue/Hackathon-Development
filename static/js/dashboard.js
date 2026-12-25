/* ==========================================================================
   CLARUS - dashboard.js
   Mobile sidebar drawer controls and accessibility helpers.
   ========================================================================== */

document.addEventListener("DOMContentLoaded", function () {
  var sidebar = document.querySelector("[data-dash-sidebar]");
  var backdrop = document.querySelector("[data-dash-backdrop]");
  var openBtn = document.querySelector("[data-dash-menu-open]");
  var closeBtns = document.querySelectorAll("[data-dash-menu-close]");

  if (!sidebar || !backdrop || !openBtn) {
    return;
  }

  var focusableSelector =
    "a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex='-1'])";

  var setOpen = function (isOpen) {
    sidebar.classList.toggle("is-open", isOpen);
    backdrop.classList.toggle("is-visible", isOpen);
    openBtn.setAttribute("aria-expanded", isOpen ? "true" : "false");
    document.body.style.overflow = isOpen ? "hidden" : "";

    if (isOpen) {
      var firstFocusable = sidebar.querySelector(focusableSelector);
      if (firstFocusable) {
        window.setTimeout(function () {
          firstFocusable.focus();
        }, 10);
      }
    } else {
      openBtn.focus();
    }
  };

  openBtn.addEventListener("click", function () {
    setOpen(true);
  });

  closeBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      setOpen(false);
    });
  });

  backdrop.addEventListener("click", function () {
    setOpen(false);
  });

  // Close the drawer when a navigation link is activated (mobile UX).
  sidebar.querySelectorAll("a, button[type='submit']").forEach(function (el) {
    el.addEventListener("click", function () {
      if (sidebar.classList.contains("is-open")) {
        setOpen(false);
      }
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && sidebar.classList.contains("is-open")) {
      setOpen(false);
      return;
    }

    // Simple focus trap while the drawer is open.
    if (event.key === "Tab" && sidebar.classList.contains("is-open")) {
      var focusables = Array.prototype.slice.call(
        sidebar.querySelectorAll(focusableSelector)
      );
      if (focusables.length === 0) {
        return;
      }
      var first = focusables[0];
      var last = focusables[focusables.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });
});