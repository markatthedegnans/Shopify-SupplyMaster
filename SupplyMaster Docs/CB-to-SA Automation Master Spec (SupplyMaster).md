# CB to Shopify Admin Automation Master Spec (SupplyMaster)

## 1) Objective
Fully automate import and lifecycle sync of approved Cutter & Buck pre-decorated SKUs from SupplyMaster into Shopify Admin, with quality controls that prevent bad catalog, pricing, and inventory outcomes.

Scope includes:
- Product import and updates
- Price and inventory sync
- PromoStandards order flow
- Monitoring and exception handling

Scope excludes:
- Manual one-off merchandising edits unless documented as exception policy
- Non-Cutter & Buck suppliers

## 2) Collaboration Model With Copilot
Use Copilot as an operations copilot with strict output contracts.

Working rule:
- Every request to Copilot must include objective, source docs, constraints, output format, and acceptance criteria.

Prompt template:
- Objective: [single sentence]
- Source docs: [file names in this workspace]
- Constraints: [what must never happen]
- Output format: [table/checklist/SOP/CSV-ready mappings]
- Acceptance criteria: [measurable pass conditions]

Example prompt:
- Objective: Produce production-ready CB to Shopify field mapping and modifiers.
- Source docs: Project-Overview-SupplyMaster-CutterBuck.md, Available Supplier Data Fields.md, Mapping Supplier Fields to Shopify.md.
- Constraints: Do not modify SKU value; pricing must be cost-based; preserve curated catalog strategy.
- Output format: Table with Source Field, Destination Field, Modifier, Why, Test.
- Acceptance criteria: Includes Title prefix, Variant Price formula, Compare At Price, tags, and fallback logic.

Definition of done for Copilot outputs:
- Actionable in SupplyMaster UI with no missing settings
- Includes test steps and rollback path
- Uses current project constraints (pre-decorated SKU requirement, no channel exposure before QA)

## 3) Non-Negotiable Project Constraints
- Import only pre-decorated Torrey Pines SKUs for production launch.
- Keep products hidden until QA passes (no sales channels assigned until approved).
- SKU mapping remains raw supplier SKU with no modifier.
- Pricing must be formula-driven from cost, not manual edits at scale.
- Start in controlled pilot, then expand.

## 4) System Architecture
Catalog data path:
- Cutter & Buck feed -> SupplyMaster -> Shopify Admin

Order path (PromoStandards):
- Shopify order -> SupplyMaster -> C&B PromoStandards PO -> C&B ships -> tracking back to Shopify

Operational principle:
- Build manual confidence first, then move to automatic fulfillment and broader auto-sync autonomy.

## 5) Canonical SupplyMaster Configuration
Use these values unless a change request is approved and logged.

Supplier setup:
- Supplier: Cutter & Buck
- Inventory location: mapped to target Shopify location
- Safety stock buffer: 5
- Publish channel: none selected until merchandising QA sign-off
- Order Sync during pilot: Manually Fulfill Orders
- Order Sync after validation: Automatically Fulfill Orders
- Shipping defaults: UPS + GRND PREPAID (or approved equivalent)
- Blind Ship: Yes

Automatic Sync settings:
- Sync frequency: Daily
- Update settings: All Fields Except Images
- Auto create: No New Variants on Existing Products
- Unavailable products: Archive Products
- Auto Import toggle: ON after pilot passes

Rationale:
- Preserves curated merchandising control while still automating core data maintenance.

## 6) Field Mapping Baseline (CB -> Shopify)
Minimum production mappings:
- Title -> Title
  - Modifier: Torrey Pines {{ title }}
- descriptionHtml -> Description (HTML)
- vendor or brandName -> Vendor
- category -> Tags
- productType -> Product Type
- sku -> Variant SKU (no modifier)
- barcode -> Barcode
- cost -> Variant Price
  - Modifier (tiered margin):

```liquid
{% assign p = variant.cost %}
{% if p <= 30 %}{{ p | times: 2.2 | round: 2 }}
{% elsif p <= 70 %}{{ p | times: 1.9 | round: 2 }}
{% elsif p <= 120 %}{{ p | times: 1.7 | round: 2 }}
{% else %}{{ p | times: 1.5 | round: 2 }}
{% endif %}
```

- msrp -> Compare At Price
- availableQuantity -> Inventory
- weight -> Weight
  - Modifier:

```liquid
{% if variant.weight == 0 %}0.35{% else %}{{ variant.weight }}{% endif %}
```

Optional AI+ upgrade mappings:
- AI_cleanTitle -> Title (with prefix)
- AI_shopifyProductCategoryId -> Category
- AI_tags -> Tags
- AI_seoTitle -> SEO Title
- AI_seoDescription -> SEO Description
- AI_cleanHandle -> Handle

## 7) Filter Strategy (Curated Catalog)
Phase 1 test filter:
- Product filter: Style Number (or Supplier Product Id) = Equal To Any = [1 to 3 known test SKUs]

Phase 2 pilot filter:
- Product filter: Equal To Any = [approved pilot hero SKU list]
- Variant filter: Size Not Equal To Any for excluded sizes (if required)

Phase 3 scale filter:
- Expand Equal To Any with approved production hero SKU set

Important:
- Do not use standard undecorated SKUs for production if standing decorated program SKUs differ.
- Any SKU source switch requires re-validation of images, pricing, and order routing.

## 8) Rollout Plan And Gates
Stage A: Dry Run (1 to 3 SKUs)
- Configure mapping and filters
- Import
- Validate all critical fields in Shopify
- Keep products hidden from channels

Gate A pass criteria:
- Correct SKU and barcode
- Expected title prefix
- Expected price formula output
- Compare At Price present
- Variant structure correct
- Inventory non-negative and mapped

Stage B: Pilot (approved subset)
- Expand filters
- Enable daily sync
- Keep order sync manual initially
- Monitor for at least 5 to 10 real order opportunities or equivalent test coverage

Gate B pass criteria:
- No repeated sync failures
- No SKU/order mismatch incidents
- Acceptable image quality across key colors
- Pricing outputs remain consistent with policy

Stage C: Production Autopilot
- Enable automatic order sync
- Finalize full curated filter set
- Start weekly drift review cadence

Gate C pass criteria:
- PromoStandards order flow stable
- Tracking writeback observed
- Error rate within agreed tolerance

## 9) QA Checklist (Run Every Import Window)
Catalog QA:
- Titles have prefix and no malformed strings
- Descriptions populated
- Product Type and Tags populated for collection logic
- Category populated (AI+ if used)

Variant QA:
- Option values valid (color/size)
- SKU unique and present
- Barcode present where expected
- Prices and compare-at values valid

Inventory QA:
- Inventory location correct
- Buffer behavior as expected
- No negative or anomalous stock jumps

Publishing QA:
- Only approved products assigned to sales channels
- Hidden products remain hidden

## 10) Monitoring And Incident Protocol
Daily checks:
- SupplyMaster sync status
- Failed sync count
- Unavailable/archive actions

Weekly checks:
- Drift review: supplier vs Shopify deltas
- Price outlier scan
- Missing image scan

Incident severity:
- Sev 1: Wrong prices live, wrong SKU routed to order, or widespread stock mismatch
- Sev 2: Partial mapping failures or repeated sync errors affecting subset
- Sev 3: Cosmetic metadata gaps

Immediate actions for Sev 1:
- Pause publication changes
- Switch affected supplier flow to manual handling as needed
- Correct mapping/filter root cause
- Re-import test subset before broad re-sync

## 11) Copilot Operating Cadence
Weekly operating loop with Copilot:
1. Monday: Generate sync health summary and risk list.
2. Midweek: Validate mapping drift and formula integrity.
3. Friday: Generate weekly changes report and next-week action plan.

Required artifact outputs each week:
- Sync health summary
- Exception register
- Mapping change log
- Next action checklist

## 12) Governance And Change Control
Any change to these items requires explicit note in project docs:
- Variant Price formula
- Filter scope
- Order Sync mode
- Auto create behavior
- Unavailable product action

Change record minimum:
- Date
- What changed
- Why
- Risk
- Validation evidence
- Rollback method

## 13) Immediate Next Actions (Current Workspace)
1. Confirm production SKU source list is the pre-decorated Torrey Pines set.
2. Apply canonical field mappings (title prefix + cost-based price + compare-at + tags/product type).
3. Re-import small test set and validate Gate A.
4. Enable/adjust AI+ mappings if category and SEO automation are required now.
5. Move to pilot and keep order sync manual until order-flow confidence is proven.
6. Promote to automatic fulfillment after pilot gate passes.
