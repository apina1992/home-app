/* Vista telefono (predefinita) o vista PC. La scelta resta salvata su questo dispositivo.
   Basta includere questo file in una pagina per avere il pulsante in alto a destra. */
(() => {
  const radice = document.documentElement;
  const viewport = document.querySelector("meta[name=viewport]");
  const normale = viewport ? viewport.content : "";
  let pc = false;
  try { pc = localStorage.getItem("vista") === "pc"; } catch {}

  const pulsante = document.createElement("button");
  pulsante.type = "button";
  pulsante.className = "vista";

  function applica() {
    radice.classList.toggle("pc", pc);
    // Su un telefono la vista PC rimpicciolisce la pagina, come "Sito desktop" del browser.
    if (viewport) viewport.content = pc && screen.width < 900 ? "width=1100" : normale;
    pulsante.textContent = pc ? "Vista telefono" : "Vista PC";
  }
  pulsante.addEventListener("click", () => {
    pc = !pc;
    try { localStorage.setItem("vista", pc ? "pc" : "telefono"); } catch {}
    applica();
    scrollTo(0, 0);
  });
  applica();
  addEventListener("DOMContentLoaded", () => document.body.prepend(pulsante));
})();
