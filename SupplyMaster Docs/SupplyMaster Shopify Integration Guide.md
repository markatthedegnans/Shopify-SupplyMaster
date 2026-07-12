# SupplyMaster Shopify Integration Guide

This guide is for implementing and operating the SupplyMaster integration in Shopify Admin. It is documentation-driven and optimized for practical execution, automation, and troubleshooting.

## Scope and Goal

Use SupplyMaster to automate:
- Supplier catalog import
- Variant pricing updates
- Inventory syncing
- PromoStandards dropship order submission

Primary goal: configure a stable workflow that minimizes manual work while preserving control over catalog curation and margin logic.

Decorated-product goal: specifically target products with `-35492` appended to supplier product IDs so decorated images import with the product record.

## Source Documents in This Workspace

- Getting Started with SupplyMaster
- How to Filter Products for Import
- Mapping Supplier Fields to Shopify
- Customizing Fields with Liquid Formulas
- Importing Products to Your Shopify Store
- Setting Up Inventory by Warehouse Location
- How Automatic Syncing Works
- Syncing Orders with PromoStandards (ACC, SanMar, Cutter & Buck)
- Sync History, Errors & Troubleshooting
- Project-Overview-SupplyMaster-CutterBuck

## Recommended Rollout Sequence

1. Select a plan sized to expected variant volume.
2. Add supplier connection and validate credentials (where required).
3. Configure inventory location mapping and safety buffer.
4. Configure a single-product test filter for one decorated `-35492` product.
5. Import 1 test product and validate the Shopify record against the specification in this guide.
6. Configure field mappings and variant price markup logic.
7. Configure automatic sync options that control whether mapping overrides are applied.
8. Configure and test order sync (manual first, then automatic).
9. Expand filter scope from one test style to the full decorated-product set.
10. Enable/confirm auto sync cadence and monitor Sync History.

## One-Product Test Import First (Required)

Start with exactly one product import before broad rollout.

Use `products_export_test.csv` as the baseline target record.

### Test Product Filter Setup for `-35492`

In **Edit Supplier > Products for Import > Edit Filters**:

1. Add a **Product Filter**.
2. Preferred field: **Supplier Product Id**.
3. Preferred condition: **Equal To Any**.
4. Value for this test: `MQK00120-35492`.
5. Save filters and verify only one product handle is previewed.

If **Supplier Product Id** is not available, use one of these fallback patterns on the supplier field that carries the decorated suffix:

- Style Number - **Equal To Any** - MQK00120-35492
- Style Number - **Contains** - 35492
- SKU/Product ID field - **Contains** - -35492

After one-product validation passes, scale to all decorated products with:

- Field: supplier product ID/style field with suffix
- Condition: **Contains**
- Value: `-35492`

Leave **Match Case** unchecked unless supplier data requires strict case sensitivity.

Why this works: decorated image file names commonly carry the same `35492` token, helping keep product records and decorated imagery aligned.

### Expected Shopify Record Specification (from `products_export_test.csv`)

Use this checklist to validate the first import in Shopify Admin.

- Product handle: `torrey-pines-clique-dash-recycled-mens-quarter-zip-sweatshirt`
- Product title: `Torrey Pines Clique Dash Recycled Mens Quarter Zip Sweatshirt`
- Vendor: `Clique`
- Supplier product ID metafield: `MQK00120-35492`
- Product status: `active`
- Published: `false` (not auto-published to Online Store in this export snapshot)
- Gift card: `false`

Variant matrix and options:

- Option names: `Color` and `Size`
- Distinct colors: 6 (`Black Heather`, `Bottle Green Heather`, `Navy Heather`, `Red Heather`, `Royal Blue Heather`, `Silver Grey Heather`)
- Distinct sizes: 8 (`S`, `M`, `L`, `XL`, `XXL`, `XXXL`, `4XL`, `5XL`)
- Expected variants: 48 total (6 x 8)

Variant field expectations:

- Variant SKU populated on all variants (example: `MQK00120BLH-S-XH50wJ.ux5M`)
- Variant barcode populated (example: `199352808195`)
- Variant inventory tracker: `shopify`
- Variant inventory policy: `deny`
- Variant fulfillment service: `manual`
- Variant price: `24.50` across current sample variants
- Variant compare-at price: blank in sample
- Variant requires shipping: `true`
- Variant taxable: `true`

Inventory profile in sample:

- Total inventory across all variants: `10662`
- Zero-inventory variants: `2`
- Min/max per-variant inventory in sample: `0` to `572`

Image profile in sample:

- Distinct primary image URLs (`Image Src`): 6 (one per color)
- Decorated image naming pattern includes the `35492` token (example: `MQK00120BLH35492_BLH_PRO_HG.jpg`)
- Each color variant should resolve to the matching decorated image family

## Plan and Capacity Setup

SupplyMaster plans include variant and monthly update limits.

- Basic: 5,000 variants, 200,000 updates
- Pro: 50,000 variants, 2,000,000 updates
- Plus: 200,000 variants, 8,000,000 updates
- Premium: 400,000 variants, 16,000,000 updates

Estimate variant load before scaling:

`styles x colors per style x sizes per color = total variants`

If you hit variant limits, new products stop creating but existing mapped products continue syncing.

## Supplier Setup

In Manage Suppliers:

1. Add Supplier.
2. Name connection descriptively.
3. Test credentials if required.
4. Complete Inventory Settings.
5. Complete Product Settings.
6. Save supplier.

For Cutter & Buck specifically:
- Catalog connection is available without product-feed credentials.
- PromoStandards API credentials are still required for order submission.

## Inventory Configuration

In Edit Supplier > Inventory Settings:

1. Map each Shopify location to a supplier inventory source.
2. If only one Shopify location is used, map supplier inventory to that location.
3. Set Inventory Adjustment Quantity (buffer) to reduce oversell risk.

Example:
- Supplier qty = 100
- Adjustment = 5
- Shopify published qty = 95

## Filter Strategy (Critical Control Point)

Build filters before broad import.

Use product, variant, and warehouse filters as needed.
Recommended start:
- Product filter for decorated set: product-id/style field - Contains - `-35492`
- For initial controlled test: product-id/style field - Equal To Any - `MQK00120-35492`
- Optional variant filter: Size - Not Equal To Any - excluded sizes

Best practice:
1. Start with 1 decorated test style.
2. Import and verify data quality.
3. Expand to full decorated style list (`-35492` set).

Notes:
- Products must remain in active filters to keep receiving sync updates.
- If a deleted Shopify product still matches filters, it can be recreated on next sync.
- Use Filter History for rollback.

## Field Mapping and Pricing Logic

In Edit Supplier > Product Settings > Match Fields:

Keep required defaults unless intentionally changing behavior.

High-priority mapping rules:
- Variant SKU: map directly from supplier SKU, no modifier.
- Variant Price: map from supplier cost field with Liquid modifier.
- Compare At Price: map from supplier MSRP (if desired).
- Tags/Vendor/Category: map for collection and merchandising logic.

Recommended base multiplier formula (variant cost to Shopify variant price):

```liquid
{{ variant.piecePrice | times: 1.5 | round: 2 }}
```

Fallback-chain multiplier formula when suppliers may populate different cost fields:

```liquid
{% assign base = variant.salePrice | default: variant.customerPrice | default: variant.piecePrice %}
{{ base | times: 1.5 | round: 2 }}
```

Tiered multiplier formula (cost bands):

```liquid
{% assign p = variant.piecePrice %}
{% if p <= 30 %}{{ p | times: 2.2 | round: 2 }}
{% elsif p <= 70 %}{{ p | times: 1.9 | round: 2 }}
{% elsif p <= 120 %}{{ p | times: 1.7 | round: 2 }}
{% else %}{{ p | times: 1.5 | round: 2 }}
{% endif %}
```

Guardrail formula with a minimum sell price:

```liquid
{% assign calc = variant.piecePrice | times: 1.35 %}
{% if calc < 19.99 %}19.99{% else %}{{ calc | round: 2 }}{% endif %}
```

### Complete Configuration Options That Affect Mapping Overrides

Price-mapping overrides only work as expected when all supporting import/sync settings are aligned.

1. **Match Fields > Variant Price mapping row**
- Source must be your intended supplier cost field (`variant.piecePrice`, `variant.salePrice`, or fallback chain via Liquid).
- Modifier must be saved on the **Variant Price** destination row.

2. **Modifier Preview in the editor**
- Test with real supplier sample variants before saving.
- Confirm numeric output with expected rounding (typically 2 decimals).

3. **Automatic Sync > Update Settings**
- `All Fields with Images`: price override applied on updates.
- `All Fields Except Images`: price override applied on updates.
- `Only Variant Fields`: price override applied on updates.
- `Only Inventory`: price override is not applied after initial creation window.

4. **Initial 12-hour post-creation behavior**
- SupplyMaster updates all fields during this window regardless of Update Settings.
- Price mappings can still be written during this period.

5. **Automatic Sync > Auto Create Products & Variants**
- `Always Create Products & Variants`: new matching products/variants are created and receive current Variant Price mapping.
- `No New Variants on Existing Products`: existing variants still reprice via sync, but new supplier variants are blocked.
- `No New Products`: no new products to receive mapping; only existing product variants can update.
- `No New Products or Variants`: mapping affects only already-linked records.

6. **Products for Import > Filters**
- Products must remain inside active filters to keep receiving mapped price updates.
- Removing a product from filters stops ongoing pricing updates from SupplyMaster.

7. **Supplier card Auto Import toggle / Automatic Sync Frequency**
- Set schedule to ensure regular re-application of mapping logic as supplier costs change.
- Frequency options depend on supplier (`Daily` for most; `Every 6 Hours` for S&S Activewear).

8. **Action on Unavailable Products**
- `Archive Products` removes unavailable products from active selling state, preventing stale prices from remaining visible.
- `No Action` keeps products active in Shopify even when supplier data is no longer refreshing.

### Price Mapping Setup Procedure (Multiplier Model)

1. Go to **Edit Supplier > Product Settings > Match Fields**.
2. Locate the **Variant Price** destination row.
3. Confirm source field (usually `variant.piecePrice` or supplier equivalent).
4. Click **Modify** and paste your multiplier Liquid formula.
5. Preview with real variant data in the editor.
6. Save supplier.
7. Go to **Automatic Sync** and set **Update Settings** to one of:
- `All Fields with Images`
- `All Fields Except Images`
- `Only Variant Fields`
8. Confirm **Auto Create Products & Variants** mode fits your catalog policy.
9. Run/import the one-product test and verify Shopify variant price output.
10. Expand filter scope to all `-35492` products after validation.

### Compare-at Price Pairing (Optional)

If you want strikethrough pricing behavior:

1. Map **Variant Compare At Price** to MSRP (or another list-price field).
2. Keep **Variant Price** mapped with your multiplier formula from cost.
3. Verify `compare_at_price > price` on imported variants.

Always use preview before saving modifiers.

## Import and Validation Checklist

After first import, verify in Shopify Admin:

- Product titles and descriptions
- Variant structure (color/size)
- SKU and barcode integrity
- Price and compare-at logic
- Inventory quantities by location
- Product visibility/publish-channel state

Only scale after all checks pass.

## Automatic Sync Settings

In Edit Supplier > Automatic Sync:

Configure:
- Sync frequency (Never, Daily, and for some suppliers Every 6 Hours)
- Update scope (all fields, no images, only variant fields, only inventory)
- Auto-create behavior (new products and variants policy)
- Action on unavailable products (archive or no action)

Guidance:
- Use Daily for stable operations unless higher frequency is needed.
- Use Only Variant Fields or Only Inventory if product copy is curated manually.
- Use Only Variant Fields (not Only Inventory) when you need ongoing Variant Price mapping overrides.
- Use Archive Products to keep storefront clean when supplier items disappear.

## PromoStandards Order Sync Setup

In Edit Supplier > Order Settings:

1. Select Order Sync mode:
- Automatically Fulfill Orders
- Fulfill Orders at Scheduled Time
- Manually Fulfill Orders
- Disabled
2. Configure Dropship PO Number (optional Liquid).
3. Enter PromoStandards username/password.
4. Set Shipping Carrier and Shipping Service.
5. Set Blind Ship according to supplier workflow.
6. Save and test with a controlled order.

Important:
- Order Settings controls order submission.
- Automatic Sync controls product data sync, not order placement.

For Cutter & Buck:
- Default Blind Ship is Yes.
- Validate carrier/service combinations against available options.

## Troubleshooting Playbook

Use Sync History first for all failures.

If products are missing or unexpected:
- Check active filters and filter logic (And/Or operators).

If pricing is wrong:
- Check Variant Price mapping and Liquid modifier.

If inventory is zero or stale:
- Check location mapping and inventory source assignment.
- Run manual sync after mapping changes.

If orders are not submitting:
- Validate PromoStandards API credentials.
- Confirm order sync mode is not Disabled.
- Confirm SKU mapping accuracy.
- Check supplier-specific carrier/service requirements.

If sync appears stuck:
- Allow up to 1 hour for larger runs.
- Check subscription status and plan limits.
- Verify supplier connection.
- Escalate if running beyond 2 hours with no progress.

If variant creation limit appears:
- Distinguish SupplyMaster plan limit from Shopify daily variant creation cap.
- Existing products continue syncing while creation is throttled.

## Operational Guardrails

- Use a one-product test import first (`MQK00120-35492`) before broad imports.
- Keep a change log of filter and mapping updates.
- Promote manual order mode first, then automate after successful live test.
- Review Sync History after every significant configuration change.
- Treat SKU integrity as a hard requirement for reliable order sync.

## Implementation Checklist

- Supplier connection configured and verified
- Inventory location mapping finalized
- Safety stock buffer configured
- One-product `-35492` test filter created and validated
- Test product record validated against CSV specification
- Decorated-product filter pattern (`Contains -35492`) prepared for scale
- Field mappings reviewed and saved
- Pricing formula preview-tested
- Test import reviewed in Shopify Admin
- PromoStandards test order completed
- Auto sync enabled with intentional update scope
- Monitoring cadence defined (daily Sync History review)
