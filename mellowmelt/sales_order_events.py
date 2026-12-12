import frappe

def update_custom_cake_order_on_submit(doc,method = None):
    cake = doc.get("custom_cake_order")
    if not cake:
        return
    frappe.db.set_value(
        "Custom Cake Order",
        cake,
        "status",
        "Awaiting Advance Payment"
    )

def update_custom_cake_order_on_cancel(doc,method = None):
    cake = doc.get("custom_cake_order")
    if not cake:
        return
    frappe.db.set_value(
        "Custom Cake Order",
        cake,
        "status",
        "Cancelled"
    )