# SupplyMaster Observations Log

> **Project:** Shopify SupplyMaster x Cutter & Buck -- The Golf Shop at Torrey Pines
> **Purpose:** Real-time observations captured during app exploration, to be used in building an employee SOP for shoptorreypines.com.

---

## Entry Format

Each entry follows this structure:

### OBS-[NNN] -- [Short Title]
- **Date:** YYYY-MM-DD
- **Category:** [Catalog | Filters | Field Mapping | Order Sync | Inventory | Sync | AI+ | UI/UX | Pricing | General]
- **Type:** [Observation | Question | Decision]
- **Details:** Full text of the observation as submitted.
- **Context:** Relevant notes pulled from SupplyMaster documentation or project context.

---

## Observations

*(No entries yet -- log is ready for use.)*

---

### OBS-001 -- Imported products arrive in Shopify with Active status
- **Date:** 2026-06-17
- **Category:** UI/UX
- **Type:** Observation
- **Details:** The imported products arrived in Shopify's Products list with Active status, not Draft.
- **Context:** SupplyMaster's default product status is Active unless explicitly changed to Draft in Product Settings during supplier setup. The Module 3 plan called for importing as Draft; however, because no Shopify sales channels were selected in SupplyMaster's Product Settings, Active-status products are still not visible to any storefront. The no-channel default is effectively a safer guard than Draft status alone.

---

### OBS-002 -- No Shopify channels selected in SupplyMaster Product Settings
- **Date:** 2026-06-17
- **Category:** UI/UX
- **Type:** Observation
- **Details:** No Shopify channels are selected under SupplyMaster's Product Settings, so there is no risk of raw imported products being exposed on the storefront prior to review and editing.
- **Context:** A Shopify product set to Active with no assigned sales channels is not visible to customers on any channel (Online Store, POS, etc.). This is SupplyMaster's default behavior and acts as a built-in safety net for raw imports. No manual channel assignment should be made until products are reviewed and ready to publish.

---

### OBS-003 -- Product titles need a "Torrey Pines" prefix; investigating SupplyMaster AI capabilities
- **Date:** 2026-06-17
- **Category:** Field Mapping
- **Type:** Question
- **Details:** After importing raw products, the title needs editing. All published products on shoptorreypines.com are prefixed with "Torrey Pines" for SEO optimization. Raw imports only have C&B's default product title. Investigating whether SupplyMaster AI functions can modify the imported title automatically.
- **Context:** Two approaches confirmed available: (1) Without AI+ -- in Match Fields, map Title with a Modify formula: "Torrey Pines {{ title }}" to prepend the prefix on every import and sync. This is available immediately at no additional cost. (2) With AI+ ($99 one-time) -- map Title to AI_cleanTitle (which strips trademark symbols and formatting artifacts) with the same prepend: "Torrey Pines {{ AI_cleanTitle }}". Recommendation: implement the basic prepend modifier now; upgrade to AI_cleanTitle source when AI+ is enabled. Reference: Customizing Fields with Liquid Formulas.

---

### OBS-004 -- All imported images are non-decorated (standard C&B catalog images)
- **Date:** 2026-06-17
- **Category:** Catalog
- **Type:** Observation
- **Details:** All of the imported product images are non-decorated -- standard C&B wholesale catalog photography with no Torrey Pines embroidery or decoration visible.
- **Context:** Expected for standard undecorated C&B catalog SKUs. The test import used standard undecorated product IDs. Pre-decorated Torrey Pines SKUs (Model A standing program) are separate SKUs held by C&B and may include different image assets. Confirming the correct pre-decorated SKU IDs before the full hero import is critical -- importing standard blank-catalog SKUs would result in POs for undecorated goods. See Module 4 note on SKU format.

---

### OBS-005 -- Product organization fields empty: no type, no collections, no tags; Vendor correct
- **Date:** 2026-06-17
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** In Shopify's product definition page, Product Organization type is "None", no collections are identified, and no tags are populated. Vendor is correctly identified.
- **Context:** Expected with default SupplyMaster field mapping. Product Type, Collections, and Tags all require explicit Match Field configuration (Module 5). Tags are the primary driver of Smart Collections -- once category, vendor, and AI tags are mapped in Match Fields, Smart Collections self-populate automatically on re-import. Vendor populating correctly confirms the vendor field mapping is working.

---

### OBS-006 -- Shopify product category not identified
- **Date:** 2026-06-17
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** The Shopify product category field has not been identified/populated on the imported products.
- **Context:** Shopify's standard taxonomy category requires the AI Shopify Product Category ID field from SupplyMaster's AI+ enrichment to populate automatically. Without AI+, this field must be set manually per product or left blank. Enabling AI+ ($99 one-time for C&B) provides the AI_shopifyProductCategoryId field, which maps directly to Shopify's Category field via the Add AI+ Field Defaults button in Match Fields.

---

### OBS-007 -- Color and size variants appear correct
- **Date:** 2026-06-17
- **Category:** Catalog
- **Type:** Observation
- **Details:** Color and size variants on the imported products appear to be correct.
- **Context:** Positive confirmation that SupplyMaster's variant mapping for C&B color and size options is functioning correctly out of the box. No modifier needed for variant options. Inventory quantities should also be verified per variant.

---

### OBS-008 -- Imported price appears to be MSRP (not margin-targeted)
- **Date:** 2026-06-17
- **Category:** Pricing
- **Type:** Observation
- **Details:** The imported product price looks to be MSRP rather than a margin-targeted retail price.
- **Context:** Expected -- the Project Overview (Module 5) notes: "SupplyMaster's C&B default maps to MSRP." The margin-targeting Liquid formula must be configured in Match Fields (Variant Price → Modify) before the full hero import. The pricing formula targets gross margin by cost tier. This is the next critical configuration step. Products must not go live at MSRP -- re-import after formula is configured.

---

### OBS-009 -- C&B SKUs and barcodes were imported correctly
- **Date:** 2026-06-17
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** C&B's SKUs and barcodes were imported and populated on the Shopify product variants.
- **Context:** Critical positive confirmation. The SKU field is required for PromoStandards order sync -- SupplyMaster uses the mapped SKU to identify the product in the PO submitted to C&B. SKU must match C&B's format exactly and must not have a modifier applied. Barcodes populating is a bonus. Verify that SKU values match the expected C&B format before enabling order sync.

---

### OBS-010 -- Package set to Store default; weight is zero; Country of origin is blank
- **Date:** 2026-06-17
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** Package dimension is set to Store default, weight is zero, and Country of origin is blank on the imported products.
- **Context:** All three are fixable via Match Field modifiers. Weight zero: map variant weight field with modifier "{% if variant.weight == 0 %}0.35{% else %}{{ variant.weight }}{% endif %}" to set a default when supplier reports zero. Country of origin: map variant.countryOfOrigin with modifier "{{ variant.countryOfOrigin | slice: 0, 2 }}" to variant.inventoryItem.countryCodeOfOrigin (2-letter ISO code). These are lower priority than pricing formula and title prefix -- address in Module 5 field mapping pass.

### OBS-011 -- Two C&B B2B Accounts Identified: In-Store vs. Dropship Pre-Decorated SKUs
- **Date:** 2026-06-22
- **Category:** Catalog
- **Type:** Observation
- **Details:** Current B2B account (#0001007819) provides access to pre-decorated Torrey Pines products ordered for in-store inventory (up to 15 months of history). Ideal SupplyMaster catalog would be limited to pre-decorated products from orders placed in the last 6 months (assuming those SKUs still have available inventory at C&B). Mischelle Reed created a new account (#0001049499) in cbcorporate.com specifically to contain the SupplyMaster pre-decorated SKUs for the new dropship program. Login credentials: mark@tpclubcorp.com / @Pkstg01f#123.
- **Context:** This directly addresses the Module 4 blocker documented in the Project Overview (Section "NOTE (2026-06-17)"): the test import used standard undecorated catalog SKUs; the full signature style import requires the correct pre-decorated Torrey Pines SKU IDs from the dedicated standing program account. The new account (#0001049499) is the target for SupplyMaster configuration. The 6-month recency filter aligns with the goal of importing only active, in-stock pre-decorated SKUs rather than the full 15-month in-store history. Reference: Project-Overview-SupplyMaster-CutterBuck.md (Module 4, Module 6), OBS-004, OBS-009.

### OBS-012 -- Sample imported product pricing multipliers over wholesale cost
- **Date:** 2026-07-04
- **Category:** Pricing
- **Type:** Observation
- **Details:** On a sample of 3 imported products, the retail price multiplier over wholesale cost was 1.79, 1.70, and 1.72.
- **Context:** Average observed multiplier across the sample is 1.74x cost. This is a small sample and should be validated across a larger product set before confirming final pricing behavior.

### OBS-013 -- Imported products lack Shopify product organization fields
- **Date:** 2026-07-04
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** Imported products from SupplyMaster lack Shopify product organization information: Type, Collections, and Tags.
- **Context:** Reconfirms the field-mapping gap noted previously (OBS-005). Product Type, Collections, and Tags require explicit Match Field configuration before import/sync if these values should populate automatically.

### OBS-014 -- Imported products do not contain Shopify product Category information
- **Date:** 2026-07-04
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** SupplyMaster imported products do not contain Shopify product Category information.
- **Context:** Reconfirms prior category mapping gap (OBS-006). Shopify Category requires explicit mapping from a valid source field (commonly AI_shopifyProductCategoryId when AI+ is enabled) or manual assignment.

### OBS-015 -- Supplier logo image quality varies by garment color and print complexity
- **Date:** 2026-07-04
- **Category:** Catalog
- **Type:** Observation
- **Details:** Supplier logo image quality is marginally acceptable for products with very dark or very light colors, worse on neutral or medium solid hues, and sometimes unacceptable on products with detailed print designs.
- **Context:** Visual quality appears inconsistent across color contrast conditions and complex print patterns. This should be treated as a merchandising quality-control risk and reviewed before broad publication.
### OBS-016 -- Repeat test orders advanced to SUBMITTED after CB-side issue resolution
- **Date:** 2026-07-23
- **Category:** Order Sync
- **Type:** Observation
- **Details:** As a recap, the initial 3 test orders all failed for reasons investigated but ultimately never fully identified. After sharing with the CB team the underlying data about the products included in the orders, that team reported that they had solved whatever the issue was behind the initial failures. 3 new orders based on the same products has been executed and those orders progressed within SM's Orders page from PENDING, to PROCESSING, to the current status of SUBMITTED.
- **Context:** This materially changes the working signal from the 2026-07-11 failure review. SupplyMaster's manual order mode documents Pending as the pre-submit app state, and the internal workflow notes the normal downstream lifecycle as PENDING -> SUBMITTED -> CONFIRMED before shipment tracking is returned. The earlier troubleshooting guidance still applies: final status must be treated as lifecycle-based and verified after refresh, not inferred from an initial transient state. Because the same product set now advances to SUBMITTED after Cutter & Buck reported a fix on their side, the prior failures are less consistent with a stable product-mapping defect and more consistent with a supplier-side or transient integration issue that was externally resolved. Root cause remains undocumented until CB provides specifics or these orders progress beyond SUBMITTED to CONFIRMED/shipment.

### OBS-017 -- Current order test set covers single-line, dual-supplier, and mixed-cart routing cases
- **Date:** 2026-07-23
- **Category:** Order Sync
- **Type:** Observation
- **Details:** the following is being provided for added context about the current order tests:

Supply Master test order #1: 1 PRODUCT test
Includes: 1 Clique Telemark Jacket
Unlisted TELEMARK JACKET URL:
https://shoptorreypines.com/products/torrey-pines-clique-telemark-recycled-stretch-softshell-mens-full-zip-jacket

Supply Master test order #2: 2 PRODUCTS test
Includes: 1 CB Adapt FZ Jacket, 1 Clique Telemark Jacket
Unlisted ADAPT FZ JACKET URL:
https://shoptorreypines.com/products/torrey-pines-cutter-buck-adapt-recycled-soft-knit-stretch-mens-hybrid-full-zip-jacket
Unlisted TELEMARK JACKET URL:
https://shoptorreypines.com/products/torrey-pines-clique-telemark-recycled-stretch-softshell-mens-full-zip-jacket

Supply Master test order #3: MIXED PRODUCTS test
Includes: 1 CB Adapt FZ Jacket, 1 Imperial Headwear IMPX210 navy hat (should not match)
Unlisted ADAPT FZ JACKET URL:
https://shoptorreypines.com/products/torrey-pines-cutter-buck-adapt-recycled-soft-knit-stretch-mens-hybrid-full-zip-jacket
Live IMPX210 GOLF CAP URL:
https://shoptorreypines.com/collections/golf-caps/products/torrey-pines-adjustable-performance-golf-cap
- **Context:** This test set now documents three distinct routing cases that align with the existing PromoStandards troubleshooting model: a single-product control case, a multi-line supplier case, and a mixed cart containing a line that should not route through this supplier connection. The troubleshooting checklist explicitly calls for confirming that only supplier items are submitted and that non-supplier lines in mixed carts are excluded from the supplier PO path. SupplyMaster's order-sync documentation also notes that when no products match a supplier connection, that is expected behavior for manual products or items from other suppliers. This makes test order #3 a meaningful control for verifying that the Imperial hat line is ignored while the eligible SupplyMaster-linked item continues through the PO workflow.

### OBS-018 -- Immediate test matrix companion results sheet created for structured execution logging
- **Date:** 2026-07-23
- **Category:** Order Sync
- **Type:** Decision
- **Details:** Created a dedicated companion artifact to execute immediately after the current test-order batch resolves: `SupplyMaster Docs/PromoStandards-Immediate-Test-Matrix-Results-Sheet.md`. The sheet pre-fills the known product references already used in current testing (Clique Telemark, CB Adapt FZ, and Imperial IMPX210 non-match control), and provides per-control capture fields for A-F (cart composition, SKU, variant, quantity, Shopify order number, initial status, refreshed/final status, error text, and screenshot references).
- **Context:** This closes an operational gap between strategy and execution. The matrix document defines what to test; the results sheet standardizes how evidence is captured so regressions are diagnosable and support-ready without reconstruction. It also reinforces the standing rule from prior findings that initial order states are provisional and that final status must be verified after refresh.
### OBS-019 -- CB attributed first hung test batch to old SKUs
- **Date:** 2026-08-03
- **Category:** Order Sync
- **Type:** Observation
- **Details:** CB's EDI team sent a message saying that the 1st batch of submitted orders was hung up because of "old SKUs". The imported products used in those orders were deleted and we attempted to re-import 3 products to use in a new batch of test orders.
- **Context:** This aligns with the standing project constraint that production and test ordering must use the current pre-decorated Torrey Pines Cutter & Buck SKU set rather than older or standard undecorated catalog identifiers. The project overview also notes that SKU values are critical to PromoStandards routing and must match C&B's expected format exactly with no modifier applied. When a supplier-side team attributes a hold to old SKUs, treat the affected catalog set as invalid for further order testing until a clean re-import is completed from the correct decorated source set.

### OBS-020 -- Fresh re-import initially failed and CB could not reproduce
- **Date:** 2026-08-03
- **Category:** Sync
- **Type:** Observation
- **Details:** The importation of fresh products immediately failed. I shared screenshots of the errors with the EDI team but they were unable to replicate them on their installation.
- **Context:** SupplyMaster import behavior is driven by the supplier connection settings, filters, and Match Fields configuration. The import guidance calls for checking Sync History and current field mappings when an import fails, especially after deleting and recreating test products. A failure that cannot be reproduced by the vendor increases the likelihood that the issue is specific to this supplier configuration or local mapping definitions rather than a global platform outage.

### OBS-021 -- AI Shopify Product Category to Product Type mapping caused import failure
- **Date:** 2026-08-03
- **Category:** Field Mapping
- **Type:** Decision
- **Details:** I removed all custom field matching entries associated with the product settings and the import process completed successfully. A process of elimination determined which field matching definition was the root cause of the error: Source AI* Shopify Product Category > Shopify Product Type.
- **Context:** SupplyMaster's Match Fields docs state that mapping rules directly control import writes into Shopify product fields, and mapping changes take effect on the next import or sync. The AI+ field reference distinguishes AI Shopify Product Category from AI Shopify Product Category ID and recommends AI Shopify Product Category ID for Shopify's Category field, while the default AI+ Product Type mapping is AI Base Category. This makes the failing custom mapping structurally suspect and identifies it as a concrete configuration defect to avoid in future imports.

### OBS-022 -- Re-entered working field mappings and clean re-import succeeded
- **Date:** 2026-08-03
- **Category:** Field Mapping
- **Type:** Observation
- **Details:** I reentered the working field matching definitions and successfully imported the 3 products selected into SA after clearing out the previous test imports.
- **Context:** This confirms that the broader supplier connection and import pipeline were still functional once the defective Match Fields override was removed. SupplyMaster's mapping behavior applies the active mapping set on each import, so a clean re-import after pruning the bad definition is a valid recovery path for this kind of configuration error.

### OBS-023 -- New three-order batch was detected and submitted by SupplyMaster
- **Date:** 2026-08-03
- **Category:** Order Sync
- **Type:** Observation
- **Details:** Three new test orders were created in the Shopify live online store. SM detected the imported products within the orders and submitted them.
- **Context:** This is positive evidence that the re-imported products retained the internal supplier linkage needed for SupplyMaster to recognize eligible line items and initiate the PromoStandards PO flow. It also suggests the prior import failure was separable from the basic order-detection path once the products were recreated under the corrected mapping setup.

### OBS-024 -- Orders remain in SUBMITTED while CB reports nothing received yet
- **Date:** 2026-08-03
- **Category:** Order Sync
- **Type:** Question
- **Details:** After several days of appearing to be successfully submitted orders, the EDI team reported that "these orders are not showing up on our end yet" and asked that we confirm the orders "went through".
- **Context:** This extends the existing project lesson that SupplyMaster order status must be treated as lifecycle-based rather than as final proof of delivery. The troubleshooting checklist already requires verifying final state after refresh, capturing the full status timeline, and escalating with exact evidence when the app state and supplier-side receipt do not agree. A prolonged SUBMITTED state without supplier visibility is not sufficient proof that the PO was accepted downstream.

### OBS-025 -- Submitted status evidence and sync history shared with CB, pending reply
- **Date:** 2026-08-03
- **Category:** Order Sync
- **Type:** Observation
- **Details:** Screenshots of the order status (still showing as "SUBMITTED") and their associated PO details, plus a screenshot of the SM sync history log have been shared with the EDI team. Currently waiting on their response.
- **Context:** This matches the support-packet standard already defined in the PromoStandards troubleshooting checklist: provide the order status timeline, PO details, exact visible state, and supporting screenshots in one packet. The immediate next operational step is to preserve these artifacts and wait for CB or SupplyMaster to confirm whether the outbound PO was actually accepted, queued, or lost between systems.
### OBS-026 -- SM Orders page remains SUBMITTED despite confirmed CB processing
- **Date:** 2026-08-07
- **Category:** Order Sync
- **Type:** Question
- **Details:** the orders status page in SM still shows the test's status as SUBMITTED. Can you confirm that the SM documentation indicates that that the status should have been updated as the test orders were being processed by CB. Are there missing signals from CB that normally would have given SM alerts to update the status of those orders?
- **Context:** SupplyMaster docs in this workspace say order sync should forward orders and return tracking updates, but they do not clearly document an in-app terminal status taxonomy beyond queued/pending/on-hold in the Orders table. References: Syncing Orders with PromoStandards says tracking is synced back into SupplyMaster, and Supported Suppliers says order sync receives tracking numbers back. The troubleshooting and PO field map indicate status progression depends on status polling and valid status responses (`queryType`, `referenceNumber`, `statusTimeStamp` request; `statusID`, `statusName`, `validTimestamp` response) and that visible state can lag or change after refresh. Given CB has confirmed receipt, invoice generation, confirmations, and shipment emails, a persistent SUBMITTED label in SM likely indicates delayed or missing downstream status/tracking callback ingestion rather than failed fulfillment.
