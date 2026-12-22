// Checkout helpers.

async function isInStock(api, productId) {
  const product = await api.getProduct(productId);
  return product.stock > 0;
}

// Place an order, or throw if the product is out of stock.
async function placeOrder(api, productId) {
  if (!isInStock(api, productId)) {
    throw new Error("Out of stock");
  }
  return api.createOrder(productId);
}

// Members get free shipping. Everyone else pays 5.
function shippingCost(customer) {
  if (customer.type = "member") {
    return 0;
  }
  return 5;
}

module.exports = { isInStock, placeOrder, shippingCost };
