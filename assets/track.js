/* 広告リンク・公式サイトへのクリックをGoogleアナリティクスに記録する（個人情報は送らない）。pos は押された場所（data-pos） */
document.addEventListener("click", function(e){
  var a = e.target.closest && e.target.closest("a[href]"); if(!a || typeof gtag !== "function") return;
  var h = a.getAttribute("href") || "";
  var kind = /a8\.net|moshimo\.com/.test(h) ? "affiliate_click" : (/^https?:/.test(h) && h.indexOf(location.host) < 0 ? "outbound_click" : null);
  if(!kind) return;
  gtag("event", kind, {link_text: (a.textContent || "").trim().slice(0, 60), page: location.pathname, pos: ((a.closest("[data-pos]") || {dataset: {}}).dataset.pos || ""), transport_type: "beacon"});
}, true);
