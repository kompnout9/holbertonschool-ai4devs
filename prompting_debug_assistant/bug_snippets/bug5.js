function sortPrices(prices) {
    // Expecting numeric ascending order
    return prices.sort();
}

const cartPrices = [100, 20, 5, 1000, 15];
console.log("Sorted prices:", sortPrices(cartPrices));