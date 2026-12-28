function calculateDiscount(price, discountPercent) {
  if (typeof price !== "number" || typeof discountPercent !== "number") {
    return null;
  }
  const discountAmount = (price * discountPercent) / 100;
  const finalPrice = price - discountAmount;
  return Number(finalPrice.toFixed(2));
}

const prices = [100, 59.99, 250];
for (const p of prices) {
  console.log(calculateDiscount(p, 15));
}
