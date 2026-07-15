document.addEventListener('DOMContentLoaded', function () {
    const placeOrderButton = document.querySelector('.place-order');
    if (placeOrderButton) {
        placeOrderButton.addEventListener('click', function () {
            alert('Order processed successfully.');
        });
    }
});
