# SM Session Archive -- 2026-08-03

## Session Objective
Capture root-cause findings from the re-import failure, document current PromoStandards order-state ambiguity, and preserve escalation-ready evidence status.

---

## What Changed This Session

### 1) New CB feedback on first hung batch
- CB EDI indicated the first submitted batch was blocked due to "old SKUs."
- Prior imported products tied to those tests were removed.

### 2) Fresh import failure isolated to one mapping defect
- Fresh 3-product re-import initially failed.
- CB team could not reproduce the same failure on their side.
- Process-of-elimination identified the failing custom mapping definition:
  - Source: AI Shopify Product Category
  - Destination: Shopify Product Type
- Removing that mapping allowed import completion.

### 3) Clean re-import succeeded after restoring known-good mappings
- Working Match Fields definitions were re-entered.
- Three selected products imported successfully into Shopify Admin.

### 4) New order batch submitted, but downstream receipt still unconfirmed
- Three new live-store test orders were created.
- SupplyMaster detected eligible lines and submitted orders.
- After several days, CB EDI reported those orders were not visible on their end.
- SupplyMaster still showed SUBMITTED on the shared screenshots.

### 5) Evidence packet sent and awaiting response
- Shared with CB EDI:
  - Order status screenshots (SUBMITTED)
  - PO detail screenshots
  - SupplyMaster sync history screenshot
- Current state: waiting for CB response/trace outcome.

---

## Artifacts Updated

1. Observations/SupplyMaster-Observations-Log.md
- Added OBS-019 through OBS-025 covering:
  - old SKU attribution
  - import failure and isolation
  - successful re-import
  - submitted-without-receipt scenario
  - evidence handoff status

2. Repo memory
- Added durable notes that:
  - AI Shopify Product Category -> Product Type mapping caused import failure in this environment
  - SUBMITTED must be treated as provisional until supplier-side acceptance is confirmed

---

## Working Truths (Carry Forward)

1. Order-state caution remains active.
- SUBMITTED is not final proof of supplier receipt.
- Confirmation requires supplier-side acknowledgment and status progression.

2. Field-mapping safety rule added.
- Do not reintroduce the AI Shopify Product Category -> Product Type mapping.
- Use AI defaults/model-aligned mappings for Category and Product Type fields.

3. Re-import recovery path is validated.
- If import fails after mapping edits, remove suspect custom mappings, re-test import, then re-add proven-safe definitions incrementally.

4. Escalation evidence quality remains strong.
- Continue bundling order timeline, exact visible status, PO details, and sync history in one packet.

---

## Suggested Next Session Start Point

1. Obtain CB confirmation on whether each submitted PO was:
- received,
- queued,
- rejected, or
- not transmitted to their intake layer.

2. For each affected order, record:
- any CB-side reference/transaction identifiers,
- rejection reason text (if any), and
- timestamped status timeline.

3. If CB still cannot trace the orders, escalate to SupplyMaster support with the existing packet and request outbound transaction traceability for each Shopify order.
