class OrderManagement:
    def process_order(self, products, coupon_code=None):
        subtotal = 0
        category_discount = 0

        for prod in products:
            if prod['quantity'] < 0:
                raise ValueError("Negative quantity")
            if prod['quantity'] == 0:
                continue

            item_total = prod['quantity'] * prod['unit_price']
            subtotal += item_total

            # Category specific rules
            if prod['category'] == "Electronics" and prod['quantity'] >= 2:
                category_discount += item_total * 0.10 # 10% off bulk electronics

        # Coupon validation
        coupon_discount = 0
        if coupon_code == "SAVE20":
            coupon_discount = subtotal * 0.20
        elif coupon_code and coupon_code != "SAVE20":
            coupon_discount = 0 # Invalid coupon handles gracefully

        total_discount = min(category_discount + coupon_discount, 500) # Max limit 500
        tax = (subtotal - total_discount) * 0.18 # 18% GST
        shipping = 0 if (subtotal - total_discount) > 1000 else 50

        return {
            "subtotal": subtotal,
            "final_amount": max(0, subtotal - total_discount + tax + shipping)
        }
