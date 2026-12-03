// Maira Bijouterie — global JS helpers.
// Toast notifications, image skeleton loading, and QuickMarket 1-tap cart add.

document.addEventListener("DOMContentLoaded", function () {
    initToasts();
    initSkeletons();
    initQuickAdd();
});

function initToasts() {
    document.querySelectorAll(".message-toast").forEach(function (toastEl) {
        const toast = new bootstrap.Toast(toastEl, { delay: 3500 });
        toast.show();
    });
}

function initSkeletons() {
    var selectors = [
        ".product-card-img-wrap img",
        ".qm-product-img-wrap img",
        ".package-card-img-wrap img",
    ];
    document.querySelectorAll(selectors.join(",")).forEach(function (img) {
        var wrap = img.closest("a") || img.parentElement;
        if (img.complete && img.naturalWidth > 0) {
            return;
        }
        wrap.classList.add("skeleton");
        img.addEventListener("load", function () {
            wrap.classList.remove("skeleton");
        });
        img.addEventListener("error", function () {
            wrap.classList.remove("skeleton");
        });
    });
}

function updateCartIndicators(count) {
    ["qm-nav-cart-badge", "qm-bottom-cart-badge"].forEach(function (id) {
        var badge = document.getElementById(id);
        if (!badge) return;
        badge.textContent = count;
        if (count > 0) {
            badge.classList.remove("d-none");
        } else {
            badge.classList.add("d-none");
        }
    });

    var stickyBar = document.getElementById("qm-sticky-cart");
    var stickyCount = document.getElementById("qm-sticky-cart-count");
    if (stickyBar && stickyCount) {
        stickyCount.textContent = count;
        if (count > 0) {
            stickyBar.classList.remove("d-none");
        } else {
            stickyBar.classList.add("d-none");
        }
    }
}

function initQuickAdd() {
    document.addEventListener("submit", function (event) {
        var form = event.target.closest("form[data-qm-quick-add]");
        if (!form) return;

        event.preventDefault();
        var btn = form.querySelector("button[type='submit']");
        var originalText = btn ? btn.textContent : "+ Add";
        if (btn) {
            btn.disabled = true;
            btn.textContent = "...";
        }

        fetch(form.action + "?ajax=1", {
            method: "POST",
            body: new FormData(form),
            headers: { "X-Requested-With": "XMLHttpRequest" },
            credentials: "same-origin",
        })
            .then(function (res) {
                return res.json().then(function (data) {
                    return { ok: res.ok, data: data };
                });
            })
            .then(function (result) {
                if (result.ok && result.data.ok) {
                    updateCartIndicators(result.data.cart_count);
                    if (btn) {
                        btn.textContent = "Added ✓";
                        setTimeout(function () {
                            btn.textContent = originalText;
                            btn.disabled = false;
                        }, 900);
                    }
                } else if (result.data && result.data.redirect_url) {
                    window.location.href = result.data.redirect_url;
                } else if (btn) {
                    btn.textContent = originalText;
                    btn.disabled = false;
                }
            })
            .catch(function () {
                if (btn) {
                    btn.textContent = originalText;
                    btn.disabled = false;
                }
                form.submit();
            });
    });
}
