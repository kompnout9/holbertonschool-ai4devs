// Calculate the total price of items in a shopping cart including tax
function calculateTotal(cart, taxRate) {
    let subtotal = 0;

    for (let i = 0; i < cart.length; i++) {
        subtotal += cart[i].price * cart[i].quantity;
    }

    const tax = subtotal * taxRate;
    const total = subtotal + tax;
    return Number(total.toFixed(2));
// Bug: missing closing curly brace for calculateTotal

const myCart = [
    { name: "Book", price: 12.5, quantity: 2 },
    { name: "Pen", price: 1.5, quantity: 4 }
];

console.log("Total:", calculateTotal(myCart, 0.08));
