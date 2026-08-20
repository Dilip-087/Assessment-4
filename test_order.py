import pytest
from order_management import OrderManagement

def test_order_qa():
    om = OrderManagement()
    # Test 1: Multi product normal order
    prods = [{'product_id': 'P1', 'category': 'Books', 'quantity': 2, 'unit_price': 300}]
    res = om.process_order(prods)
    assert res['subtotal'] == 600

    # Test 2: Negative quantity exception handling
    bad_prods = [{'product_id': 'P2', 'category': 'Books', 'quantity': -1, 'unit_price': 300}]
    with pytest.raises(ValueError, match="Negative quantity"):
        om.process_order(bad_prods)
