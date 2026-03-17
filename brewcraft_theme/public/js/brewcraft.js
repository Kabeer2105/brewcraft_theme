// BrewCraft Theme — Custom JS
console.log("BrewCraft theme loaded");

// Smooth scroll
document.documentElement.style.scrollBehavior = "smooth";

// Cart icon counter update
function updateCartCount() {
  const cartCountEl = document.querySelector(".cart-count, .badge-cart, [data-cart-count]");
  if (!cartCountEl) return;
  try {
    fetch("/api/method/webshop.webshop.shopping_cart.cart.get_cart_count", {
      headers: { "X-Frappe-CSRF-Token": frappe?.csrf_token || "" },
    })
      .then((r) => r.json())
      .then((data) => {
        const count = data.message || 0;
        cartCountEl.textContent = count;
        cartCountEl.style.display = count > 0 ? "inline-block" : "none";
      })
      .catch(() => {});
  } catch (e) {}
}

document.addEventListener("DOMContentLoaded", function () {
  updateCartCount();

  // Highlight active nav link
  const currentPath = window.location.pathname;
  document.querySelectorAll(".navbar .nav-link").forEach((link) => {
    if (link.getAttribute("href") === currentPath) {
      link.classList.add("active");
      link.style.color = "#C8A97A";
    }
  });
});
