# PromoStandards Purchase Order Field Map (1-Page)

**Purpose:** Fast reference for how SupplyMaster builds PromoStandards PO payloads for Cutter & Buck, where each field comes from, and what commonly breaks.

**Scope:** PO submission + status lookup for Order Sync flows.

---

## 1) Envelope and Authentication

| Payload Area | Field(s) | Source in SupplyMaster | Business Meaning | Failure Pattern |
|---|---|---|---|---|
| SendPORequest | `wsVersion` | App integration constant | PromoStandards contract version | Version mismatch can trigger schema/service rejection |
| SendPORequest | `id`, `password` | Edit Supplier > Order Settings > PromoStandards credentials | Supplier API authentication | Auth failure, access denied, or endpoint rejects order |
| SendPORequest | `PO` | Built from order + supplier config | Full purchase order object | Missing or malformed object rejected |

---

## 2) PO Header (Order-Level)

| PO Field | Expected Type | Source | Meaning | High-Risk Notes |
|---|---|---|---|---|
| `orderType` | enum (`Blank`, `Sample`, `Simple`, `Configured`) | SupplyMaster order-mode mapping | Type of order being placed | Wrong enum value fails validation |
| `orderNumber` | string | Dropship PO Number template (often from Shopify order number) | Supplier-visible PO reference | Duplicate/invalid formatting may cause downstream issues |
| `orderDate` | datetime | Shopify order timestamp / submission timestamp | Official order date | Invalid datetime format fails schema |
| `lastModified` | datetime (nillable) | Submission/update timestamp | Last update marker | Missing required element can fail XSD even if nillable |
| `totalAmount` | number | Calculated from line totals (+ optional charges) | Commercial total | Math mismatch can trigger supplier business-rule errors |
| `rush` | boolean | Order policy/default | Rush handling flag | Incorrect default can alter SLA behavior |
| `currency` | string | Supplier/account currency setting | Commercial currency code | Unexpected currency can be rejected or repriced |

---

## 3) Shipment Block

| Shipment Field | Source | Meaning | High-Risk Notes |
|---|---|---|---|
| `blindShip` | Edit Supplier > Order Settings > Blind Ship | Hide supplier branding on shipment | Supplier-specific defaults differ (C&B default is Yes) |
| `FreightDetails.carrier` | Shipping Carrier setting | Carrier code for fulfillment | Unsupported carrier code rejected |
| `FreightDetails.service` | Shipping Service setting | Service level code | Service must match selected carrier domain |
| `ShipTo.ContactDetails.*` | Shopify ship-to address/contact | Final destination details | Address quality, required fields, and country/region formatting matter |
| `allowConsolidation`, `packingListRequired` | SupplyMaster defaults/policy | Packaging behavior | Incorrect assumptions can create fulfillment exceptions |

---

## 4) Line Item Block (Most Common Failure Zone)

| Line Field | Source | Meaning | High-Risk Notes |
|---|---|---|---|
| `lineType` | SupplyMaster mapping | New/repeat/reference line behavior | Invalid enum fails schema |
| `Quantity.uom`, `Quantity.value` | Shopify qty + supplier UOM mapping | Quantity request | UOM mismatch can reject or misinterpret quantity |
| `unitPrice`, `lineItemTotal` | Price mapping and line math | Commercial line values | Decimal precision and total mismatch are common issues |
| `requestedShipDate` | Policy/order timing | Requested ship target | Invalid datetime format fails validation |
| `requestedInHandsDate` | Promise date logic | Customer in-hands target | Unreasonable date can trigger supplier rules |
| `productId` / `PartArray.Part.partId` | Supplier SKU mapping | Exact supplier catalog identifier | Wrong supplier SKU is a top cause of XSD/business-rule failures |
| `lineItemGroupingId` | SupplyMaster grouping logic | Groups related parts/lines | Missing required int fails schema |
| `allowPartialShipments` | Supplier/order policy | Partial ship permission | Wrong value may block fulfillment strategy |

**Critical operational lesson from your testing:** incorrect SKU-to-supplier association (for example non-C&B SKU in C&B PO context) can fail PO validation.

---

## 5) Response and Status Lifecycle

| Step | Field(s) | Meaning | What to Check |
|---|---|---|---|
| PO submit response | `transactionId` | Supplier transaction reference | Save for support escalation and traceability |
| PO submit response | `ServiceMessageArray` (`code`, `severity`, `description`) | Validation and processing messages | Treat `Error` as failure even if UI initially looks queued/processing |
| Status poll request | `queryType`, `referenceNumber`, `statusTimeStamp` | Status query criteria | Confirm the correct reference is being queried |
| Status poll response | `statusID`, `statusName`, `additionalExplanation`, `validTimestamp` | Finalized status state | A post-refresh status can flip from apparent success to failed |

---

## 6) Field Provenance Quick Matrix

| Data Origin | Typical PO Fields |
|---|---|
| Shopify order | order date, ship-to contact/address, quantities, order references |
| SupplyMaster Order Settings | credentials, PO number pattern, carrier/service, blind ship |
| Supplier mapping layer | productId/partId, UOM interpretation, allowed enums/codes |
| Calculated at submit time | totals, timestamps, grouping IDs |

---

## 7) Pre-Submit Validation Checklist (Fast)

1. Credentials valid for PromoStandards order API (not just catalog/feed access).
2. Every line item maps to the correct supplier catalog identifier (`partId`/`productId`).
3. Carrier and service code combination is valid for the supplier.
4. Required datetime and numeric fields are populated and correctly formatted.
5. Line math reconciles (`unitPrice * qty` aligns with line total and order total).
6. Blind ship setting matches customer expectation and supplier default behavior.
7. Keep transaction IDs and full error messages for every failed submission.

---

## Source Files in This Workspace

- `SupplyMaster Docs/PurchaseOrder.xml`
- `SupplyMaster Docs/OrderStatus.xml`
- `SupplyMaster Docs/Syncing Orders with PromoStandards (ACC, SanMar, Cutter & Buck).md`
- `Observations/SM-Test-Session-2026-07-09-Findings.md`
