// The only place to change links. Set helpGroupUrl once the WhatsApp help group exists.
window.CTF = {
  platformUrl: "https://ctf-web-744436426679.asia-south1.run.app",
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
