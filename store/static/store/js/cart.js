document.addEventListener('DOMContentLoaded', function () {
    const addButton = document.querySelector('.add-to-cart');
    if (addButton) {
        addButton.addEventListener('click', function () {
            const productId = addButton.dataset.productId;
            alert('Product ' + productId + ' added to cart.');
        });
    }
});
