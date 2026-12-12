
import frappe

def update_cake_order_on_manufacture(doc, method=None):
    if doc.purpose != "Manufacture":
        return
    if not doc.work_order:
        return
    work_order = frappe.get_doc("Work Order",doc.work_order)
    if work_order.status != "Completed":
        return
    sales_order_name = work_order.sales_order
    if not sales_order_name:
        return
    sales_order = frappe.get_doc("Sales Order",sales_order_name)
    cake_order_name = sales_order.get("custom_cake_order")
    if not cake_order_name:
        return
    frappe.db.set_value("Custom Cake Order",cake_order_name,"status","Ready for Pickup")
