/* Väljer rätt lands App Store-sida. Utan land i länken visar Apple den amerikanska sidan på engelska.
   Landet tas från telefonens eller datorns språkinställning. Inget sparas och inget skickas.
   Okänt land: vanliga länken, som förut. Lägg till ett land: skriv landskoden i LAND, efter att ha öppnat
   apps.apple.com/xx/app/id6825012438 och sett att sidan finns. */
(function () {
  var LAND = " se no dk fi gb au ca de fr es ";
  var SPRAK = { sv: "se", nb: "no", nn: "no", no: "no", da: "dk", fi: "fi", de: "de", fr: "fr", es: "es" };
  window.psAppStore = function (url, sidsprak) {
    var alla = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    var d = String(alla[0] || "").toLowerCase().split(/[-_]/), region = d.length > 1 ? d[d.length - 1] : "";
    var land = d[0] === "sv" ? "se" : region.length === 2 ? (LAND.indexOf(" " + region + " ") >= 0 ? region : "") : SPRAK[d[0]] || "";
    /* svensk sida men telefonen på till exempel engelska (USA): den svenska butikssidan */
    if (!land && sidsprak === "sv") land = "se";
    return land ? url.replace("apps.apple.com/app/", "apps.apple.com/" + land + "/app/") : url;
  };
  function ratta() {
    document.querySelectorAll('a[href*="apps.apple.com/app/"]').forEach(function (a) { a.href = window.psAppStore(a.href, document.documentElement.lang); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ratta); else ratta();
})();
