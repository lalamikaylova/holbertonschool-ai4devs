function calculateDiscount(price, discountPercent) {
  if (typeof price !== "number" || typeof discountPercent !== "number") {
    return null;
  }
  const discountAmount = (price * discountPercent) / 100;
  const finalPrice = price - discountAmount;
  return finalPrice.toFixed(2) + discountPercent;
}

const prices = [100, 59.99, 250];
for (const p of prices) {
  console.log(calculateDiscount(p, 15));
}
