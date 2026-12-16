// Utilitaires globaux + composants Alpine.
// Build CSP d'Alpine : les attributs x-* ne contiennent que des noms de propriétés ou de méthodes ;
// toute logique vit ici, dans des composants nommés (Alpine.data). Pas de hx-on, pas de onclick.

document.addEventListener("alpine:init", () => {
  // Toast : window.dispatchEvent(new CustomEvent("toast", { detail: "Enregistré" }))
  Alpine.data("toast", () => ({
    visible: false,
    message: "",
    timer: null,
    show(event) {
      this.message = event.detail;
      this.visible = true;
      clearTimeout(this.timer);
      this.timer = setTimeout(() => (this.visible = false), 3500);
    },
  }));

  // Onglets Bitcoin / Ether de la rubrique « Les courbes ».
  Alpine.data("onglets", () => ({
    choix: "BTC",
    get btc() {
      return this.choix === "BTC";
    },
    get eth() {
      return this.choix === "ETH";
    },
    montrer(event) {
      this.choix = event.currentTarget.dataset.crypto;
    },
  }));

  // Le bouton « ? » rouvre la fenêtre du jeu.
  Alpine.data("aide", () => ({
    ouvrir() {
      window.dispatchEvent(new CustomEvent("ouvrir-aide"));
    },
  }));

  // Fenêtre du jeu : montrée à la première visite seulement, puis par le « ? ».
  Alpine.data("bienvenue", () => ({
    premiereVisite() {
      if (!localStorage.getItem("bienvenue-vue")) {
        localStorage.setItem("bienvenue-vue", "1");
        this.$el.showModal();
      }
    },
    montrer() {
      this.$el.showModal();
    },
    clicFond(event) {
      if (event.target === this.$el) this.$el.close(); // clic sur le flou, hors de la fenêtre
    },
  }));
});

// Erreurs HTMX → toast (le serveur renvoie un texte court pour les requêtes HTMX en erreur).
const toast = (message) => window.dispatchEvent(new CustomEvent("toast", { detail: message }));
document.addEventListener("htmx:responseError", (e) => toast(e.detail.xhr.responseText || "Erreur"));
document.addEventListener("htmx:sendError", () => toast("Connexion impossible"));

// PWA : service worker (HTTPS ou localhost uniquement).
if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) {
  navigator.serviceWorker.register("/sw.js").catch(() => {});
}
