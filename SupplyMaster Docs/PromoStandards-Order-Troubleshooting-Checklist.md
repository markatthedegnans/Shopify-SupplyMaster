# PromoStandards Order Troubleshooting Checklist

Use this checklist when a PO fails, gets skipped unexpectedly, or changes status after refresh.

## 5-Minute Triage (Quick First Pass)

- [ ] Confirm this order should route to this supplier connection.
- [ ] Confirm only supplier items are being submitted (no non-supplier lines mixed into PO).
- [ ] Open failed order Details and copy exact error text.
- [ ] Check Product Mappings for the ordered SKU/variant and confirm link to correct supplier product/variant.
- [ ] Verify PromoStandards credentials and shipping carrier/service settings on this supplier connection.
- [ ] Recheck status after refresh to confirm final state (not just initial Processing/Pending).

If triage finds an issue:
- Fix mapping/settings first, then run a single-SKU controlled retest.

If triage does not find an issue:
- Continue with the full checklist below and escalate with the support packet section.

---

## 1) Start a Case File (Do this first)

- [ ] Record Shopify order number
- [ ] Record expected supplier (example: Cutter & Buck)
- [ ] Record supplier connection name in SupplyMaster
- [ ] Take screenshot of Shopify order page
- [ ] Take screenshot of SupplyMaster Orders tab row
- [ ] Save exact error text from Details (if available)
- [ ] Record date/time of submit and date/time of failure

Notes:
- Keep one order per case file to avoid mixing facts.

---

## 2) Check Which Items Should Go to Which Supplier

- [ ] List each line item in the Shopify order
- [ ] Mark each line as supplier item or non-supplier item
- [ ] Confirm only supplier-eligible lines should be sent in this PO
- [ ] If order is mixed, confirm non-supplier items are excluded from supplier PO path

Stop and fix before retest if:
- A non-supplier item appears to be routed to supplier submission.

---

## 3) Check Product Link in Product Mappings

- [ ] Open Product Mappings for the supplier connection
- [ ] Find the Shopify product used in the failed order
- [ ] Confirm it is linked to the correct supplier product
- [ ] If missing, add mapping
- [ ] If linked to wrong supplier product, correct mapping

Notes:
- Products imported directly by SupplyMaster are usually auto-linked, but verify anyway.

---

## 4) Check Variant Mapping Row by Row

- [ ] For each ordered variant, confirm the mapped supplier variant is correct
- [ ] Confirm one Shopify variant maps to one unique supplier variant
- [ ] Resolve any duplicate mapping warnings
- [ ] Confirm "No Mapping (Preserve)" is intentional where used

Stop and fix before retest if:
- Any ordered variant maps to the wrong supplier variant or a duplicate target.

---

## 5) Validate Supplier Identifiers

- [ ] Confirm supplier product id matches expected supplier catalog product
- [ ] Confirm variant/part identifier (partId) is correct for each ordered variant
- [ ] Spot-check a few IDs directly against supplier catalog data

Stop and fix before retest if:
- ID looks close but not exact, or belongs to a different supplier catalog.

---

## 6) Validate Supplier Order Settings

- [ ] PromoStandards username is correct
- [ ] PromoStandards password is correct
- [ ] Shipping carrier is valid for this supplier
- [ ] Shipping service is valid for selected carrier
- [ ] Blind Ship is set as intended
- [ ] Order Sync mode is as intended (Manual/Scheduled/Automatic)

Notes:
- PromoStandards order credentials may differ from product-feed credentials.

---

## 7) Run a Controlled Retest

- [ ] Create a test order with one known-good supplier SKU only
- [ ] Avoid mixed carts for this retest
- [ ] Submit manually (recommended for troubleshooting)
- [ ] Record exact submit time
- [ ] Capture initial app status

Goal:
- Prove clean-path success on a minimal case before broader testing.

---

## 8) Verify Final Status (Not Just Initial Status)

- [ ] Refresh and re-check order status after initial submit state
- [ ] Confirm final state (Success/Failed/etc.)
- [ ] Record any status transition (example: Processing to Failed)
- [ ] Save screenshots of each status transition

Notes:
- Initial status can be temporary. Always verify final state.

---

## 9) Capture Failure Details Immediately (If Retest Fails)

- [ ] Copy exact error message text from Details
- [ ] Record which line item appears to fail
- [ ] Record status timestamp(s)
- [ ] Save screenshots of details and order row
- [ ] Save any transaction reference shown

Goal:
- Preserve evidence before logs rotate or UI updates.

---

## 10) Escalate with a Clean Support Packet

Include all of the following:
- [ ] Supplier connection name
- [ ] Shopify order number
- [ ] Expected supplier
- [ ] Status timeline (example: Pending to Processing to Failed)
- [ ] Exact error text
- [ ] Relevant screenshots
- [ ] Any transaction id/reference id

Ask support to confirm:
- [ ] Internal product/variant linkage used at submit time
- [ ] Outbound PO line identifiers sent for failed line(s)
- [ ] Exact supplier-side rejection reason

---

## 11) Confirm the Fix and Prevent Repeat Issues

- [ ] Re-test with one single-supplier order
- [ ] Re-test with one mixed order (supplier + non-supplier)
- [ ] Verify no wrong-line routing in mixed order
- [ ] Save known-good SKU test set for future checks
- [ ] Re-run this checklist after re-imports, relinks, or bulk mapping changes

---

## Quick Outcome Log

- Case date:
- Shopify order:
- Supplier connection:
- Root cause:
- Fix applied:
- Retest result:
- Follow-up actions:
