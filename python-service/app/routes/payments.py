from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app import db
from app.models.order import Order
from app.services.payment_service import calculate_tax, apply_discount

payments_bp = Blueprint("payments", __name__)


@payments_bp.route("/calculate", methods=["POST"])
@jwt_required()
def calculate_total():
    """Calculate the total for a cart before placing an order."""
    data = request.get_json()

    if not data or "order_id" not in data:
        return jsonify({"error": "Missing required field: order_id"}), 400

    user_id = get_jwt_identity()
    order_id = data["order_id"]
    
    order = Order.query.filter_by(id=order_id, user_id=int(user_id)).first()
    if not order:
        return jsonify({"error": "Order not found"}), 404

    # Use the original subtotal from the order for calculation to prevent repeated discounts
    original_subtotal = float(order.subtotal)
    discount_code = data.get("discount_code")

    tax = calculate_tax(original_subtotal)

    discount_amount = 0
    discounted_subtotal = original_subtotal
    
    # Only apply discount if a new discount code is provided AND it's not already applied
    if discount_code:
        if order.discount_code and order.discount_code == discount_code:
            # Discount already applied to this order, use its existing discounted subtotal
            discounted_subtotal = float(order.subtotal) - float(order.discount_amount)
            discount_amount = float(order.discount_amount)
        else:
            # Apply the new discount to the original subtotal
            discounted_subtotal, discount_amount = apply_discount(original_subtotal, discount_code)

    total = discounted_subtotal + tax

    return jsonify({
        "subtotal": original_subtotal, # Return original subtotal for clarity
        "discount_code": discount_code,
        "discount_amount": discount_amount,
        "discounted_subtotal": discounted_subtotal,
        "tax": tax,
        "total": total,
    }), 200


@payments_bp.route("/checkout", methods=["POST"])
@jwt_required()
def checkout():
    """Process payment for an order."""
    data = request.get_json()

    if not data or "order_id" not in data:
        return jsonify({"error": "Missing required field: order_id"}), 400

    user_id = get_jwt_identity()
    order = Order.query.filter_by(id=data["order_id"], user_id=int(user_id)).first()

    if not order:
        return jsonify({"error": "Order not found"}), 404

    if order.status != "pending":
        return jsonify({"error": f"Order is already {order.status}"}), 400

    # Simulate payment processing
    order.status = "paid"
    # INC-008 fix: import logging
    import logging
    logging.info(f"Payment processed for order {order.id}, total: {order.total}")
    db.session.commit()

    return jsonify({
        "message": "Payment processed successfully",
        "order": order.to_dict(),
    }), 200

