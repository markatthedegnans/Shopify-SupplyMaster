# PromoStandards Immediate Test Matrix

**Purpose:** Define the next controlled order tests to run immediately after the current batch reaches a stable final state.

**Scope:** SupplyMaster order-routing and PromoStandards PO validation for the current Shopify/SupplyMaster environment.

---

## Use This Matrix After the Current Batch Only If

- [ ] All current batch orders have been refreshed and their latest final-visible statuses recorded
- [ ] Any order that remains in a provisional state (`Pending`, `Processing`, `Submitted`) has been rechecked after a reasonable wait window
- [ ] The specific SKU/variant that behaved cleanly in the current batch is identified as the baseline control SKU
- [ ] Order Sync remains in manual mode for controlled submission

---

## Test Design Rules

1. Change only one variable at a time whenever possible.
2. Keep screenshots of Shopify order, SupplyMaster order row, and final status for every test.
3. Record exact cart composition, variant, quantity, and submit timestamp.
4. Do not run the next higher-complexity test until the lower-complexity control behaves as expected.
5. If a control fails, stop expansion and diagnose that failure before adding new variables.

---

## Product Roles for This Matrix

Use these role labels while building the tests:

- **Baseline eligible SKU:** the current batch item that first proves a clean end-to-end path in SupplyMaster
- **Alternate eligible variant:** the same product family as the baseline SKU, but a different color and/or size
- **Second eligible supplier SKU:** a different supplier-linked item expected to route successfully
- **Intentional non-match item:** `Imperial Headwear IMPX210 navy hat`

If the current batch establishes both a known-good Cutter & Buck item and a known-good Clique item, keep them documented separately rather than treating them as interchangeable controls.

---

## Immediate Post-Batch Test Sequence

| Control ID | Test Name | Cart Composition | Variable Being Tested | Expected SupplyMaster Behavior | Failure Meaning if It Breaks |
|---|---|---|---|---|---|
| A | Baseline repeat control | 1 qty of the baseline eligible SKU | System stability on a known-good path | Order appears in App Orders, submits cleanly, and advances through the same status path as the successful current-batch control | The environment is not yet stable enough for broader testing |
| B | Variant-linkage control | 1 qty of the alternate eligible variant of the same product | Variant mapping (`partId` / supplier variant linkage) | Order routes the same as Control A with only the variant changed | Product-level mapping may be correct while variant-level linkage is wrong |
| C | Quantity control | 2 qty of the same baseline eligible SKU on one line | Quantity handling, commercial math, and inventory validation | One clean routed line with quantity two; no rejection due to quantity or total calculations | The line may map correctly at qty 1 but fail when quantity or totals are evaluated |
| D | Same-supplier multi-line control | 1 qty each of two different eligible SKUs from the same supplier connection | Multi-line PO construction within one supplier context | Both eligible lines remain in one clean supplier workflow with no line-level rejection | One item may be valid alone but break when the PO contains multiple supplier lines |
| E1 | Mixed-cart exclusion control | 1 qty of an eligible supplier SKU plus 1 qty of the intentional non-match item | Mixed-cart line exclusion | The eligible supplier line continues through the supplier workflow; the non-match item is excluded from that supplier PO path | SupplyMaster may be attempting to route non-supplier lines incorrectly |
| E2 | Mixed-cart order-position control | Same as E1, but add the non-match item to cart first and the eligible supplier SKU second | Line-order sensitivity in routing logic | Same result as E1 regardless of cart-entry order | Routing behavior may be sensitive to line position rather than product eligibility |
| F | Cross-product repeat control | Re-run the cleanest multi-line case from D or E after a short delay | Repeatability across separate submissions | Same composition yields the same outcome on a second run | Earlier success may have been transient rather than reproducible |

---

## Recommended Execution Order

Run the matrix in this order:

1. Control A
2. Control B
3. Control C
4. Control D
5. Control E1
6. Control E2
7. Control F

Reasoning:
- A proves the environment is stable right now.
- B isolates variant linkage before adding line complexity.
- C tests quantity without changing product identity.
- D tests multi-line supplier PO behavior without mixed-cart ambiguity.
- E1 and E2 test exclusion behavior for non-supplier lines.
- F confirms repeatability before moving to broader production confidence.

---

## Expected Evidence to Capture Per Test

For each control, record:

- Shopify order number
- Date/time submitted
- Supplier connection name
- Product title(s)
- SKU(s)
- Variant(s)
- Quantity per line
- Initial SupplyMaster status
- Refreshed/final visible status
- Any error text from Details
- Screenshots of Shopify order and SupplyMaster order row

---

## Stop Conditions

Stop the matrix and diagnose before continuing if any of the following occurs:

- Control A fails or regresses from the current batch's successful pattern
- Control B fails while A succeeds
- Control C fails while A succeeds
- Any mixed-cart test attempts to send the Imperial hat through the supplier PO path
- Any status appears successful initially but changes after refresh

If a stop condition occurs, use the workflow in `SupplyMaster Docs/PromoStandards-Order-Troubleshooting-Checklist.md` before running additional tests.

---

## Minimal Pass Standard Before Broader Confidence

Treat the environment as materially improved only after all of the following are true:

1. Control A succeeds twice on separate submissions.
2. Control B succeeds for at least one alternate variant.
3. Control D succeeds for a same-supplier two-line PO.
4. One mixed-cart control confirms the non-match item is excluded correctly.
5. At least one test order progresses beyond `Submitted` to confirmed downstream behavior when status polling and supplier-side processing complete.

---

## Suggested Outcome Log Template

| Control ID | Shopify Order # | Result | Final Status | Notes |
|---|---|---|---|---|
| A |  |  |  |  |
| B |  |  |  |  |
| C |  |  |  |  |
| D |  |  |  |  |
| E1 |  |  |  |  |
| E2 |  |  |  |  |
| F |  |  |  |  |
