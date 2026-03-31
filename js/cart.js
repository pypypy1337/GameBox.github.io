const CART_KEY = "gamebox_cart";

function getCart() {
    try {
        const raw = localStorage.getItem(CART_KEY);
        return raw ? JSON.parse(raw) : [];
    } catch (error) {
        return [];
    }
}

function saveCart(cart) {
    localStorage.setItem(CART_KEY, JSON.stringify(cart));
}

function parsePrice(priceText) {
    const digits = priceText.replace(/[^\d]/g, "");
    return Number(digits || 0);
}

function formatPrice(value) {
    return `${value.toLocaleString("ru-RU")} ₽`;
}

function getTotalCount(cart) {
    return cart.reduce((sum, item) => sum + item.qty, 0);
}

function updateCartBadge() {
    const badge = document.getElementById("cart-count");
    if (!badge) {
        return;
    }
    const cart = getCart();
    badge.textContent = String(getTotalCount(cart));
}

function addToCart(product) {
    const cart = getCart();
    const existing = cart.find((item) => item.id === product.id);
    if (existing) {
        existing.qty += 1;
    } else {
        cart.push({ ...product, qty: 1 });
    }
    saveCart(cart);
    updateCartBadge();
}

function getProductFromCard(card) {
    const title = card.querySelector("h3")?.textContent?.trim() || "Товар";
    const priceText = card.querySelector(".product-price")?.textContent?.trim() || "0 ₽";
    const image = card.querySelector(".product-image")?.getAttribute("src") || "";
    const category = document.querySelector(".catalog-section h2")?.textContent?.trim() || "Каталог";
    const id = `${category}-${title}`;

    return {
        id,
        title,
        category,
        price: parsePrice(priceText),
        image,
    };
}

function initCatalogButtons() {
    const buttons = document.querySelectorAll(".product-card .product-btn");
    buttons.forEach((button) => {
        button.addEventListener("click", () => {
            const card = button.closest(".product-card");
            if (!card) {
                return;
            }
            const product = getProductFromCard(card);
            addToCart(product);
            button.textContent = "Добавлено";
            setTimeout(() => {
                button.textContent = "В корзину";
            }, 900);
        });
    });
}

function renderCart() {
    const list = document.getElementById("cart-items");
    const total = document.getElementById("cart-total");
    if (!list || !total) {
        return;
    }

    const cart = getCart();
    if (cart.length === 0) {
        list.innerHTML = '<p class="cart-empty">Корзина пока пуста.</p>';
        total.textContent = "Итого: 0 ₽";
        return;
    }

    list.innerHTML = cart
        .map(
            (item) => `
            <article class="cart-item" data-id="${item.id}">
                <img class="cart-item-image" src="${item.image}" alt="${item.title}">
                <div class="cart-item-info">
                    <h3>${item.title}</h3>
                    <p>${item.category}</p>
                    <p>${formatPrice(item.price)}</p>
                </div>
                <div class="cart-item-actions">
                    <button class="cart-action" data-action="decrease">-</button>
                    <span>${item.qty}</span>
                    <button class="cart-action" data-action="increase">+</button>
                    <button class="cart-remove" data-action="remove">Удалить</button>
                </div>
            </article>
        `
        )
        .join("");

    const totalValue = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
    total.textContent = `Итого: ${formatPrice(totalValue)}`;
}

function initCartPage() {
    const list = document.getElementById("cart-items");
    if (!list) {
        return;
    }

    list.addEventListener("click", (event) => {
        const button = event.target.closest("button");
        if (!button) {
            return;
        }

        const itemNode = button.closest(".cart-item");
        if (!itemNode) {
            return;
        }
        const id = itemNode.dataset.id;
        const action = button.dataset.action;
        const cart = getCart();
        const item = cart.find((entry) => entry.id === id);
        if (!item) {
            return;
        }

        if (action === "increase") {
            item.qty += 1;
        } else if (action === "decrease") {
            item.qty -= 1;
            if (item.qty <= 0) {
                const index = cart.findIndex((entry) => entry.id === id);
                cart.splice(index, 1);
            }
        } else if (action === "remove") {
            const index = cart.findIndex((entry) => entry.id === id);
            cart.splice(index, 1);
        }

        saveCart(cart);
        updateCartBadge();
        renderCart();
    });

    const clearButton = document.getElementById("clear-cart");
    if (clearButton) {
        clearButton.addEventListener("click", () => {
            saveCart([]);
            updateCartBadge();
            renderCart();
        });
    }

    renderCart();
}

document.addEventListener("DOMContentLoaded", () => {
    updateCartBadge();
    initCatalogButtons();
    initCartPage();
});
