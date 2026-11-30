/* Bağlantıyla gelinen bölümün açılır kutusunu açar.
   İçindekiler, arama sonucu ya da başka bir sayfadan "#çapa" ile gelindiğinde:
   - hedef bir açılır kutunun içindeyse o kutu (ve üstündeki kutular) açılır,
   - hedef bir başlıksa ve hemen ardından açılır kutu geliyorsa o kutu açılır. */
(function () {
  function ac() {
    var id = decodeURIComponent(window.location.hash.slice(1));
    if (!id) return;
    var hedef = document.getElementById(id);
    if (!hedef) return;
    for (var ust = hedef.parentElement; ust; ust = ust.parentElement) {
      if (ust.tagName === "DETAILS") ust.open = true;
    }
    if (/^H[1-6]$/.test(hedef.tagName)) {
      var sonraki = hedef.nextElementSibling;
      if (sonraki && sonraki.tagName === "DETAILS") sonraki.open = true;
    }
  }
  function sonra() { window.setTimeout(ac, 0); }
  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(sonra);
  } else {
    document.addEventListener("DOMContentLoaded", sonra);
  }
  window.addEventListener("hashchange", sonra);
  document.addEventListener("click", function (olay) {
    var bag = olay.target.closest && olay.target.closest('a[href*="#"]');
    if (bag) window.setTimeout(ac, 50);
  });
})();
