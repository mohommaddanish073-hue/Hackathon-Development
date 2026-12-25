/* ==========================================================================
   CLARUS - interactions.js
   Landing-page interactions: mobile menu, scroll-spy, scroll header effect.
   ========================================================================== */
(function () {
  "use strict";

  var header = document.querySelector("[data-site-header]");
  var toggle = document.querySelector("[data-menu-toggle]");
  var menu = document.querySelector("[data-mobile-menu]");

  // --- Scroll header effect ---
  function updateHeader() {
    if (!header) return;
    if (window.scrollY > 8) {
      header.classList.add("is-scrolled");
    } else {
      header.classList.remove("is-scrolled");
    }
  }
  window.addEventListener("scroll", updateHeader, { passive: true });
  updateHeader();

  // --- Mobile menu ---
  function openMenu() {
    if (!menu) return;
    menu.classList.add("is-open");
    menu.setAttribute("aria-hidden", "false");
    if (toggle) toggle.setAttribute("aria-expanded", "true");
    document.body.style.overflow = "hidden";
  }

  function closeMenu() {
    if (!menu) return;
    menu.classList.remove("is-open");
    menu.setAttribute("aria-hidden", "true");
    if (toggle) toggle.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
    if (toggle) toggle.focus();
  }

  if (toggle) {
    toggle.addEventListener("click", function () {
      if (menu && menu.classList.contains("is-open")) {
        closeMenu();
      } else {
        openMenu();
      }
    });
  }

  if (menu) {
    menu.querySelectorAll("[data-menu-close]").forEach(function (el) {
      el.addEventListener("click", closeMenu);
    });
    menu.querySelectorAll("[data-menu-link]").forEach(function (link) {
      link.addEventListener("click", closeMenu);
    });
  }

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menu && menu.classList.contains("is-open")) {
      closeMenu();
    }
  });

  // --- Smooth scroll for anchor links ---
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener("click", function (e) {
      var id = link.getAttribute("href");
      if (!id || id === "#") return;
      var target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      var offset = (header ? header.offsetHeight : 0) + 8;
      var top = target.getBoundingClientRect().top + window.pageYOffset - offset;
      window.scrollTo({ top: top, behavior: "smooth" });
    });
  });

  // --- Scroll-spy for active nav link ---
  var navLinks = document.querySelectorAll("[data-nav-link]");
  var sections = [];
  navLinks.forEach(function (link) {
    var href = link.getAttribute("href");
    if (href && href.indexOf("#") === 0 && href.length > 1) {
      var el = document.querySelector(href);
      if (el) sections.push({ link: link, el: el });
    }
  });

  function updateActive() {
    var scrollPos = window.scrollY + (header ? header.offsetHeight : 0) + 40;
    var current = null;
    sections.forEach(function (s) {
      if (s.el.offsetTop <= scrollPos) {
        current = s;
      }
    });
    navLinks.forEach(function (l) {
      l.classList.remove("is-active");
      l.removeAttribute("aria-current");
    });
    if (current) {
      current.link.classList.add("is-active");
      current.link.setAttribute("aria-current", "location");
    }
  }
  window.addEventListener("scroll", updateActive, { passive: true });
  updateActive();
})();