// The only place to change links. Update platformUrl after the platform deploys,
// and helpGroupUrl once the WhatsApp help group exists.
window.CTF = {
  platformUrl: "https://REPLACE-AFTER-DEPLOY.invalid",
  helpGroupUrl: "",
  starterRepo: "https://github.com/Muzaffar-codes07/agent-day1",
};

document.addEventListener("DOMContentLoaded", function () {
  var urls = {
    platform: window.CTF.platformUrl,
    help: window.CTF.helpGroupUrl,
    starter: window.CTF.starterRepo,
  };
  document.querySelectorAll("[data-link]").forEach(function (el) {
    var url = urls[el.getAttribute("data-link")];
    var live = url && url.indexOf("REPLACE-AFTER-DEPLOY") === -1;
    if (live) {
      el.setAttribute("href", url);
    } else {
      el.removeAttribute("href");
      el.setAttribute("aria-disabled", "true");
      el.textContent = el.textContent + " (opens soon)";
    }
  });
});
