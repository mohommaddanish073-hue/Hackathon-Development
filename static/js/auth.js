/* ==========================================================================
   CLARUS - auth.js
   Small, progressive-enhancement helpers for authentication pages:
   1. Show/hide password toggle.
   2. Highlight the selected role card (Client / Freelancer).
   3. Prevent double form submission with a clear loading label.
   ========================================================================== */

document.addEventListener("DOMContentLoaded", function () {
  // 1. Password visibility toggles
  document.querySelectorAll("[data-password-toggle]").forEach(function (button) {
    button.addEventListener("click", function () {
      var targetId = button.getAttribute("data-password-toggle");
      var input = document.getElementById(targetId);
      if (!input) {
        return;
      }

      var icon = button.querySelector("i");
      var isHidden = input.type === "password";
      input.type = isHidden ? "text" : "password";
      button.setAttribute("aria-label", isHidden ? "Hide password" : "Show password");
      button.setAttribute("aria-pressed", isHidden ? "true" : "false");

      if (icon) {
        icon.classList.toggle("bi-eye", !isHidden);
        icon.classList.toggle("bi-eye-slash", isHidden);
      }
    });
  });

  // 2. Role card selection highlight
  var roleInputs = document.querySelectorAll("input[name='role'][type='radio']");
  if (roleInputs.length > 0) {
    var syncRoleCards = function () {
      roleInputs.forEach(function (radio) {
        var card = radio.closest(".auth-role-option");
        if (card) {
          card.classList.toggle("is-selected", radio.checked);
        }
      });
    };

    roleInputs.forEach(function (radio) {
      radio.addEventListener("change", syncRoleCards);
    });
    syncRoleCards();
  }

  // 3. Submit button loading state (prevents accidental double clicks)
  document.querySelectorAll("form[data-auth-form]").forEach(function (form) {
    form.addEventListener("submit", function () {
      var submitBtn = form.querySelector("button[type='submit'][data-loading-text]");
      if (!submitBtn || submitBtn.disabled) {
        return;
      }
      var loadingText = submitBtn.getAttribute("data-loading-text");
      submitBtn.disabled = true;
      submitBtn.textContent = loadingText;
    });
  });
});

  // 4. Password strength meter (signup only)
  var passwordInput = document.getElementById("id_password1");
  var strengthBox = document.getElementById("password-strength");
  if (passwordInput && strengthBox) {
    var strengthLabel = strengthBox.querySelector(".auth-strength-label");
    var labels = ["Weak", "Fair", "Good", "Strong"];
    var updateStrength = function () {
      var value = passwordInput.value;
      if (!value) {
        strengthBox.classList.remove("is-visible");
        return;
      }
      strengthBox.classList.add("is-visible");
      var score = 0;
      if (value.length >= 8) score += 1;
      if (/[A-Za-z]/.test(value) && /\d/.test(value)) score += 1;
      if (value.length >= 12) score += 1;
      if (/[^A-Za-z0-9]/.test(value)) score += 1;
      if (score < 1) score = 1;
      strengthBox.classList.remove("auth-strength--1", "auth-strength--2", "auth-strength--3", "auth-strength--4");
      strengthBox.classList.add("auth-strength--" + score);
      if (strengthLabel) {
        strengthLabel.textContent = labels[score - 1];
      }
    };
    passwordInput.addEventListener("input", updateStrength);
    updateStrength();
  }
