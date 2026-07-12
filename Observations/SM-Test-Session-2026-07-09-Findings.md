# SupplyMaster Order Sync Test Session — Findings Archive
**Date:** July 9, 2026
**Tester:** Mark Degnan
**Context:** Initial validation of SupplyMaster manual order fulfillment workflow with S&S Activewear / Cutter & Buck (PromoStandards)
**Order Sync Mode:** Manually Submit Purchase Orders in App

---

## Test Scenarios Executed

| Test | Description | Shopify Order | Result |
|------|-------------|---------------|--------|
| SM Test 1 | Single SM product, manual fulfillment via SM | SO-28190 | ❌ FAILED — XSD validation error |
| SM Test 2 | Multiple SM products, manual fulfillment via SM | SO-28194 | ❌ FAILED — XSD validation error |
| SM Test 3 | Single SM + single non-SM product, manual fulfillment | SO-28195 | ❌ FAILED — status flipped after page refresh |
| SM Test 4 | Single SM product, cancelled in SA before manual submission | (deleted) | ⏭️ SKIPPED — Manually skipped; status changed PENDING → SKIP |

---

## Key Findings

### 1. Root Cause of XSD Validation Failures

**Error Message:**
```
request failed XSD validation: There is an error in XML document (38, 80)..
```

**Root Cause Identified:** Non-Cutter & Buck (non-C&B) SKUs were incorrectly included in the PromoStandards PO payload sent to Cutter & Buck.

| Order | SKUs in Order | C&B SKUs | Non-C&B SKUs | Outcome |
|-------|---------------|----------|--------------|---------|
| SO-28190 | MQO00055DN-XXXL-XH50wJ.ux5M | 0 | 1 (Clique) | ❌ XSD Error |
| SO-28194 | MCC00032NVBU-L-XH50wJ.ux5M, MQO00055DN-XXL-XH50wJ.ux5M | 1 | 1 (Clique) | ❌ XSD Error |
| SO-28195 | MCC00032NVBU-XXL-XH50wJ.ux5M, IMPX210P-NV | 1 | 1 (non-SM) | ❌ Failed after refresh |

**Conclusion:** SupplyMaster's SKU-to-supplier association logic incorrectly linked Clique products (`MQO*` prefix) to the Cutter & Buck supplier connection. When these SKUs were queued for a C&B PO, the XML payload failed XSD validation because the SKUs do not exist in C&B's catalog/schema.

**Test 3 Status Revision:** Test 3 initially appeared to enter PROCESSING, but after a page refresh the status changed to FAILED.

---

### 2. Cancellation Handling (SM Test 4)

**Observation:**
- SupplyMaster does **not** automatically detect or remove POs from the App Orders queue when the corresponding Shopify order is cancelled.
- Manual intervention is required via the **Skip** action.
- Status transition observed: `PENDING` → `SKIP`
- Available actions on queued POs: Hold, Skip, Submit Now

**Implication:** Staff must monitor for cancelled orders and manually skip associated POs to prevent erroneous submissions.

---

### 3. No Pre-Submission PO Preview

**Observation:**
- The SupplyMaster App Orders view does not expose PO line item details before clicking **Submit Now**.
- Staff cannot verify what will be sent to the supplier until after submission (or via post-submission PO view).

**Implication:** Relies entirely on the accuracy of SKU-to-supplier matching. Pre-submission verification requires cross-referencing the Shopify order number against the original order in Shopify Admin.

---

### 4. Mixed Fulfillment Order Handling (SM Test 3)

**Observation:**
- Mixed SM + non-SM orders arrive in Shopify Admin as a single unified order with all items marked "Unfulfilled."
- Shopify's native workflow would generate one shipping label for all items unless manually split.
- SM items must be manually split and marked "In Progress" (or fulfilled via SupplyMaster tracking write-back).
- Non-SM items remain "Unfulfilled" until a local shipping label is generated.

**Timeline from SO-28195:**
- 5:28 PM — Order placed
- 59 min ago — Note added ("SM Test 3")
- 52 min ago — Fulfillment split for 1 item (C&B jacket)
- 47 min ago — 1 item marked "In Progress" (C&B jacket)
- Non-SM cap (IMPX210P-NV) remained Unfulfilled

**Implication:** Mixed orders require manual order splitting in Shopify Admin. This is a critical operational consideration for customer communication, partial shipment notifications, and gift service application.

---

### 5. SKU Suffix Anomaly

**Observation:**
- All test order SKUs included the suffix `-XH50wJ.ux5M` (e.g., `MCC00032NVBU-XXL-XH50wJ.ux5M`).
- This appears to be a Shopify variant ID or cache-busting token appended during product creation/import.
- Despite the suffix, Test 3's C&B SKU was correctly matched and processed.

**Hypothesis:** The suffix is likely not the root cause of the XSD failures. The supplier association (Clique vs. C&B) remains the primary factor, but Test 3's refresh-triggered FAILED status indicates an additional downstream failure mode.

---

## Action Items

| Priority | Action | Owner | Status |
|----------|--------|-------|--------|
| High | Audit all products linked to C&B supplier connection; identify and reassign Clique (`MQO*`) products | — | Open |
| High | Re-test order sync with confirmed C&B-only orders after SKU association fix | — | Open |
| Medium | Document SKU-to-supplier association issue for SupplyMaster support escalation (if root cause unclear) | — | Open |
| Medium | Establish policy for handling cancelled orders in App Orders (Skip vs. Hold) | — | Open |
| Low | Investigate whether SupplyMaster can expose PO preview before Submit Now | — | Open |
| Low | Develop procedure for mixed fulfillment order splitting and gift service coordination | — | Open |

---

## Supporting Evidence

**Order PDFs (Screenshots folder):**
- `The Golf Shop at Torrey Pines · Orders · SO-28190 · Shopify.pdf`
- `The Golf Shop at Torrey Pines · Orders · SO-28194 · Shopify.pdf`
- `The Golf Shop at Torrey Pines · Orders · SO-28195 · Shopify.pdf`

**Error Screenshot:**
- XSD validation error dialog captured during Test 1 / Test 2 failure investigation.

---

## Next Session Priorities

1. Fix SKU-to-supplier associations (remove Clique products from C&B connection)
2. Re-execute SM Test 1 and SM Test 2 with valid C&B SKUs
3. Capture post-submission observations (CB/SM API responses, timing, status transitions)
4. Document physical receipt observations upon product arrival
5. Begin multi-shipment / gift handling analysis for customer experience planning

---

## Session Conclusion

The test session successfully identified a critical integration issue: **incorrect SKU-to-supplier associations causing XSD validation failures on PromoStandards PO submissions.** The root cause was isolated to Clique products being queued for Cutter & Buck POs. Test 3 initially appeared successful but must now be treated as FAILED because status changed after page refresh.

Additional operational insights were captured regarding cancellation handling, lack of PO preview, and mixed fulfillment order management — all of which inform the production readiness checklist and customer experience planning.

**Session archived:** July 9, 2026
