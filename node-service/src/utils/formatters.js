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
  // The product.price from Sequelize's DECIMAL type might be a Decimal object
  // whose toString() method can include locale-specific formatting (e.g., "$1,200.00").
  // parseFloat() cannot handle these characters and returns NaN.
  // We convert it to a string, remove all non-numeric and non-decimal point characters,
  // then parse it to ensure a valid float.
  const priceString = String(product.price);
  const cleanedPriceString = priceString.replace(/[^0-9.]/g, "");

  return {
    id: product.id,
    name: product.name,
    description: product.description,
    price: parseFloat(cleanedPriceString),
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

