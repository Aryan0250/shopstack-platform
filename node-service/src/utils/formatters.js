/**
 * Format a user object for API response.
 */
function formatUserResponse(user) {
  return {
    id: user.id,
    email: user.email,
    name: user.name,
    role: user.role,
    avatar: user.profile.avatar,
    bio: user.profile.bio,
    joinedAt: user.createdAt,
  };
}

/**
 * Format a product for API response.
 */
function formatProductResponse(product) {
  let priceValue = product.price;

  // Handle null/undefined prices by defaulting to 0
  if (priceValue === null || priceValue === undefined) {
    priceValue = 0;
  } else if (typeof priceValue === 'string') {
    // Remove non-numeric characters (like currency symbols or thousands separators)
    // but keep decimal point and leading minus sign.
    priceValue = priceValue.replace(/[^0-9.-]/g, "");
    priceValue = parseFloat(priceValue);
  }
  // If priceValue is already a number, parseFloat will return it as is.

  // Ensure the final price is a valid number, defaulting to 0 if parsing failed
  if (isNaN(priceValue)) {
    priceValue = 0;
  }

  return {
    id: product.id,
    name: product.name,
    description: product.description,
    price: priceValue,
    stock: product.stock,
    category: product.category,
    createdAt: product.createdAt,
  };
}

/**
 * Build pagination metadata.
 */
function paginate(page, limit) {
  const parsedPage = parseInt(page, 10) || 1;
  const parsedLimit = parseInt(limit, 10) || 10;

  const offset = parsedPage * parsedLimit;

  return {
    limit: parsedLimit,
    offset: offset,
    page: parsedPage,
  };
}

module.exports = {
  formatUserResponse,
  formatProductResponse,
  paginate,
};

