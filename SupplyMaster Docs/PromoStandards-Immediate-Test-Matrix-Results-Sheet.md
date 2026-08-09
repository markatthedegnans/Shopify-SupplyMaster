# PromoStandards Immediate Test Matrix - Results Sheet

Use this sheet while executing `PromoStandards-Immediate-Test-Matrix.md`.

---

## Product Reference Set (Pre-Filled)

- **Product P1 (Clique Telemark Jacket):**
  https://shoptorreypines.com/products/torrey-pines-clique-telemark-recycled-stretch-softshell-mens-full-zip-jacket
- **Product P2 (CB Adapt FZ Jacket):**
  https://shoptorreypines.com/products/torrey-pines-cutter-buck-adapt-recycled-soft-knit-stretch-mens-hybrid-full-zip-jacket
- **Product P3 (Intentional non-match, Imperial IMPX210 hat):**
  https://shoptorreypines.com/collections/golf-caps/products/torrey-pines-adjustable-performance-golf-cap

Note:
- Replace placeholder variant/SKU values below with the exact selections used at checkout.
- If current-batch final outcomes identify a different item as baseline, update Control A/C baseline rows before execution.

---

## Session Header

- Test date:
- Operator:
- SupplyMaster supplier connection under test:
- Order Sync mode confirmed Manual (Yes/No):
- Current-batch final statuses recorded (Yes/No):
- Baseline eligible product selected (P1 or P2 or other):
- Baseline eligible SKU:
- Baseline variant (color/size):

---

## Control Execution Cards

### Control A - Baseline repeat control
- Objective: Prove immediate stability on known-good path.
- Planned cart:
  - 1 x baseline eligible product (default candidate: P2)
- Actual cart used:
  - Product title:
  - SKU:
  - Variant:
  - Qty:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

### Control B - Variant-linkage control
- Objective: Validate variant-level mapping by changing only variant.
- Planned cart:
  - 1 x same product family as Control A, different color and/or size
- Actual cart used:
  - Product title:
  - SKU:
  - Variant:
  - Qty:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

### Control C - Quantity control
- Objective: Validate qty/totals behavior with fixed product identity.
- Planned cart:
  - 2 x same SKU/variant used in Control A
- Actual cart used:
  - Product title:
  - SKU:
  - Variant:
  - Qty:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

### Control D - Same-supplier multi-line control
- Objective: Validate 2-line PO construction within one supplier context.
- Planned cart:
  - 1 x eligible SKU #1 (default candidate: P2)
  - 1 x eligible SKU #2 (use second known-good supplier-linked item)
- Actual cart used:
  - Line 1 product title:
  - Line 1 SKU:
  - Line 1 variant:
  - Line 1 qty:
  - Line 2 product title:
  - Line 2 SKU:
  - Line 2 variant:
  - Line 2 qty:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

### Control E1 - Mixed-cart exclusion control
- Objective: Confirm non-supplier line exclusion from supplier PO path.
- Planned cart:
  - 1 x eligible supplier-linked item (default candidate: P2)
  - 1 x P3 intentional non-match
- Actual cart used:
  - Eligible line product title:
  - Eligible line SKU:
  - Eligible line variant:
  - Eligible line qty:
  - Non-match line product title:
  - Non-match line SKU:
  - Non-match line variant:
  - Non-match line qty:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

### Control E2 - Mixed-cart order-position control
- Objective: Confirm outcome is independent of cart line-entry order.
- Planned cart:
  - Same as E1, but add P3 first and eligible item second
- Actual cart used:
  - Line-entry order captured (Yes/No):
  - First-added line title:
  - First-added line SKU:
  - Second-added line title:
  - Second-added line SKU:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

### Control F - Cross-product repeat control
- Objective: Prove repeatability by rerunning the cleanest complex case.
- Planned cart:
  - Re-run whichever passed cleanest between D and E
- Actual cart used:
  - Cart composition:
  - SKU(s):
  - Variant(s):
  - Qty per line:
- Shopify order #:
- Submit timestamp:
- Initial SupplyMaster status:
- Refreshed/final visible status:
- Result (Pass/Fail):
- Error text (if any):
- Screenshot references:
- Notes:

---

## Quick Summary Table

| Control | Shopify Order # | Initial Status | Final Visible Status | Pass/Fail | Key Note |
|---|---|---|---|---|---|
| A |  |  |  |  |  |
| B |  |  |  |  |  |
| C |  |  |  |  |  |
| D |  |  |  |  |  |
| E1 |  |  |  |  |  |
| E2 |  |  |  |  |  |
| F |  |  |  |  |  |

---

## Stop/Escalation Trigger Check

Mark any that occurred:

- [ ] Control A failed/regressed
- [ ] Control B failed while A passed
- [ ] Control C failed while A passed
- [ ] Mixed-cart test attempted to route P3 through supplier PO
- [ ] Initial success changed to failure after refresh

If any box is checked, run the checklist in `SupplyMaster Docs/PromoStandards-Order-Troubleshooting-Checklist.md` before additional expansion.
