(function () {
  "use strict";

  // Prevent the site from being framed by other origins (clickjacking).
  if (window.top !== window.self) {
    try { window.top.location = window.self.location.href; } catch (e) { document.documentElement.style.display = "none"; }
  }

  document.addEventListener("DOMContentLoaded", function () {
    // Mobile menu
    var toggle = document.querySelector(".menu-toggle");
    var menu = document.getElementById("menu");
    if (toggle && menu) {
      toggle.addEventListener("click", function () {
        var open = menu.classList.toggle("open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && menu.classList.contains("open")) {
          menu.classList.remove("open");
          toggle.setAttribute("aria-expanded", "false");
          toggle.focus();
        }
      });
    }

    // Gauge chart: metal toggle and search
    var table = document.getElementById("gauge-table");
    if (table) {
      var buttons = document.querySelectorAll("[data-metal]");
      buttons.forEach(function (btn) {
        btn.addEventListener("click", function () {
          var metal = btn.getAttribute("data-metal");
          table.classList.remove("show-cu", "show-al");
          table.classList.add("show-" + metal);
          buttons.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        });
      });
      var search = document.getElementById("gauge-search");
      var rows = table.tBodies[0].rows;
      search.addEventListener("input", function () {
        var q = search.value.trim().replace(",", ".");
        for (var i = 0; i < rows.length; i++) {
          var r = rows[i];
          var show = !q || r.getAttribute("data-swg") === q || r.getAttribute("data-mm").indexOf(q) === 0;
          r.hidden = !show;
        }
      });
    }

    // Enquiry form: compose an email in the visitor's mail app
    var form = document.getElementById("enquiry");
    if (form) {
      var params = new URLSearchParams(window.location.search);
      var preset = { copper: "Enamelled Copper Winding Wire", aluminium: "Aluminium Winding Wire" }[params.get("product")];
      if (preset) form.elements.product.value = preset;

      var status = form.querySelector(".form-status");
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        status.classList.remove("err");
        if (form.elements.website.value) return; // bot trap

        var required = ["name", "phone", "product"];
        for (var i = 0; i < required.length; i++) {
          var el = form.elements[required[i]];
          if (!el.value.trim() || !el.checkValidity()) {
            status.textContent = "Please complete the " + el.labels[0].textContent.replace("*", "").trim().toLowerCase() + " field.";
            status.classList.add("err");
            el.focus();
            return;
          }
        }
        var email = form.elements.email;
        if (email.value && !email.checkValidity()) {
          status.textContent = "Please enter a valid email address.";
          status.classList.add("err");
          email.focus();
          return;
        }

        var f = function (n) { return form.elements[n].value.trim(); };
        var lines = [
          "Name: " + f("name"),
          "Company: " + f("company"),
          "Phone: " + f("phone"),
          "Email: " + f("email"),
          "Product: " + f("product"),
          "Enquiry type: " + f("type"),
          "Size and quantity: " + f("size"),
          "",
          f("message")
        ];
        var subject = f("type") + " enquiry: " + f("product") + (f("company") ? " (" + f("company") + ")" : "");
        var to = form.getAttribute("data-email");
        window.location.href = "mailto:" + to +
          "?subject=" + encodeURIComponent(subject) +
          "&body=" + encodeURIComponent(lines.join("\n"));
        status.textContent = "Your email app should now open with the enquiry. If it does not, please write to " + to + ".";
      });
    }
  });
})();
