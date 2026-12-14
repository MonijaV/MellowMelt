# MellowMelt – Bakery Management Custom App

## Business Overview

MellowMelt is a bakery business with an in-house manufacturing kitchen and a retail outlet. This project extends ERPNext with bakery-specific functionality to manage personalized cake orders, customization pricing, quotation generation, and order tracking.

## Customizations Implemented

### 1. Custom DocTypes

Created four custom DocTypes under the Mellowmelt module:

- **Custom Cake Order:** Captures customer details, cake specifications, filling, decoration preferences, delivery requirements, reference images, and order status.
- **Cake Customization Pricing:** A Single DocType used to maintain effective dates and centralized customization pricing.
- **Cake Customization Rate:** A child table that stores filling, decoration, and message options with their respective surcharge amounts and enabled status.
- **Custom Cake Price Breakdown:** A child table that maintains individual pricing components, descriptions, and amounts for customized cake orders.

### 2. Customer-Facing Web Form

Developed a public Web Form that allows customers to submit personalized cake requests without logging into ERPNext.

- Captures customer and contact information, cake specifications, and delivery preferences.
- Supports reference image uploads and special instructions.

### 3. Customization Pricing and Quotation Generation

Implemented a configurable pricing mechanism for personalized cakes.

- Maintains surcharge rates for different fillings, decorations, and personalized messages.
- Validates pricing configurations based on their enabled status and effective date.
- Calculates the final cake price by combining the base item price and applicable customization charges.
- Automatically generates a Quotation with a detailed price breakdown.
- Links the generated Quotation to the corresponding Custom Cake Order.

### 4. ERPNext Custom Field Integration

Extended standard ERPNext transactions with custom fields to maintain the connection between custom cake requests and the sales process.

| ERPNext DocType | Custom Fields |
|---|---|
| Quotation | Custom Cake Order, Custom Cake Price Breakdown, Required Delivery Date |
| Sales Order | Custom Cake Order, Custom Cake Price Breakdown |
| Delivery Note | Custom Cake Order, Custom Cake Price Breakdown |
| Sales Invoice | Custom Cake Order, Custom Cake Price Breakdown |

### 5. Automated Order Status Management

Implemented Python document event handlers using Frappe's `doc_events` hooks to automatically update Custom Cake Order statuses based on ERPNext document events.

- Quotation submission and cancellation update the order approval status.
- Sales Order submission and cancellation update the payment and cancellation status.
- Work Order submission updates the order to In Production.
- Manufacture Stock Entry submission updates the order to Ready for Pickup after checking the linked Work Order and Sales Order.
- Delivery Note submission updates the order to Completed.

### 6. Dashboard and Analytics

Created dashboard components to monitor custom cake orders and their progress.

**Number Cards:**
- Total Custom Cake Orders
- Awaiting Quotation
- Created & Awaited Approval
- Awaiting Advance Payment
- Confirmed
- In Production
- Ready for Pickup
- Completed
- Cancelled

**Dashboard Charts:**
- Custom Cake Orders by Cake Type
- Custom Cake Orders by Status
- Monthly Custom Cake Orders

These dashboard components help monitor order distribution, status, and monthly trends.

## Custom Cake Order Workflow

The customization connects customer requests with ERPNext's existing sales and manufacturing processes.

**Workflow:**

Customer Request → Custom Cake Order → Quotation → Sales Order → Work Order → Manufacture Stock Entry → Delivery Note → Sales Invoice

Order statuses are updated automatically as the transaction progresses through the workflow.
