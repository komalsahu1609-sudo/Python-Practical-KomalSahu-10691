# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 2
# Question No: 2.1

from datetime import datetime

def calculate_bill(cart):
    total = 0

    for item, details in cart.items():
        total += details["price"] * details["quantity"]

    discount = total * 0.10
    taxable_amount = total - discount
    gst = taxable_amount * 0.18
    final_amount = taxable_amount + gst

    return total, discount, gst, final_amount