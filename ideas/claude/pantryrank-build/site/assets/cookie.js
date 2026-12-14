// Cookie notice. PantryRank sets one essential cookie (pr_s, only if you sign in) and uses no analytics or advertising cookies,
// so this is a notice with one button, not a choice. If tracking is ever added, replace it with a real consent banner first.
(function () {
  var KEY = "pantryrank-cookie-notice-v1";
  try { if (localStorage.getItem(KEY)) return; } catch (e) {}
  var root = document.body.dataset.root || "";
  var css = document.createElement("style");
  css.textContent = ".ck{position:fixed;left:12px;right:12px;bottom:12px;z-index:80;max-width:760px;margin:0 auto;background:#15301c;color:#fff;border-radius:10px;padding:16px 18px;box-shadow:0 8px 30px rgba(0,0,0,.3);display:flex;gap:16px;align-items:center;flex-wrap:wrap;font:400 15px/1.45 'PR Sans','Segoe UI',Arial,sans-serif}" +
    ".ck p{flex:1 1 320px;margin:0}.ck a{color:#fff;font-weight:700;text-decoration:underline;text-underline-offset:3px}.ck button{flex:0 0 auto;min-height:44px;padding:0 22px;border:0;border-radius:8px;background:#fff;color:#15301c;font:700 16px 'PR Sans','Segoe UI',Arial,sans-serif;cursor:pointer}" +
    ".ck button:focus-visible,.ck a:focus-visible{outline:3px solid #cfe6b8;outline-offset:2px}";
  document.head.appendChild(css);
  var box = document.createElement("div");
  box.className = "ck"; box.setAttribute("role", "region"); box.setAttribute("aria-label", "Cookie notice");
  box.innerHTML = "<p><b>Cookies:</b> we use one essential cookie, only if you sign in, to keep you signed in. We don't use advertising or tracking cookies. <a href=\"" + root + "privacy.html#cookies\">Cookie details</a></p><button type=\"button\">OK</button>";
  box.querySelector("button").addEventListener("click", function () {
    try { localStorage.setItem(KEY, "1"); } catch (e) {}
    box.remove();
  });
  document.body.appendChild(box);
})();
