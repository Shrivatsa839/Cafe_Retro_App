let cart = [];

document.addEventListener("DOMContentLoaded", () => {
    updateCart();

    const video = document.querySelector(".video-bg video");
    if (video && typeof video.play === "function") {
        video.play().catch(() => {
            console.warn("Video autoplay blocked. Showing background image instead.");
        });
    }
});

function addToCart(name, price) {
    let item = cart.find(i => i.name === name);

    if (item) item.qty++;
    else cart.push({ name, price, qty: 1 });

    updateCart();
}

function updateCart() {
    const container = document.getElementById("cart-items");
    const totalBox = document.getElementById("cart-total");
    const countBox = document.getElementById("cart-count");

    if (!container || !totalBox || !countBox) return;

    container.innerHTML = "";

    let total = 0;
    let count = 0;

    if (cart.length === 0) {
        container.innerHTML = '<p class="cart-empty">Your cart is empty. Add a luxury item to begin.</p>';
    }

    cart.forEach((item, i) => {
        total += item.price * item.qty;
        count += item.qty;

        container.innerHTML += `
            <div class="cart-item">
                <p>${item.name}<span>₹${item.price} x ${item.qty}</span></p>
                <div class="cart-buttons">
                    <button onclick="changeQty(${i}, -1)">-</button>
                    <button onclick="changeQty(${i}, 1)">+</button>
                    <button onclick="removeItem(${i})">Remove</button>
                </div>
            </div>
        `;
    });

    totalBox.innerText = total;
    countBox.innerText = count;
}

function changeQty(i, v) {
    if (!cart[i]) return;
    cart[i].qty += v;
    if (cart[i].qty <= 0) cart.splice(i, 1);
    updateCart();
}

function removeItem(i) {
    cart.splice(i, 1);
    updateCart();
}

function clearCart() {
    cart = [];
    updateCart();
}

function toggleCart() {
    document.getElementById("cart-sidebar").classList.toggle("active");
}

function checkout() {
    if (cart.length === 0) {
        alert("Your cart is empty. Add something special before checking out.");
        return;
    }

    fetch("/checkout", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ cart })
    })
        .then((response) => response.json())
        .then((data) => {
            if (data.redirect) {
                window.location.href = data.redirect;
            } else if (data.error) {
                alert(data.error);
            }
        })
        .catch(() => alert("Unable to process checkout. Please try again."));
}
