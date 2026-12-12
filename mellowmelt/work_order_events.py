
import frappe
def update_cake_order_on_submit(doc, method=None):
    if not doc.sales_order:
        return
    sales_order = frappe.get_doc("Sales Order",doc.sales_order)
    cake = sales_order.get("custom_cake_order")
    if not cake:
        return
    frappe.db.set_value(
        "Custom Cake Order",
        cake,
        "status",
        "In Production")
