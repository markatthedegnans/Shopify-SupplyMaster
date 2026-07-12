# CB to Shopify Admin One-Session Execution Checklist

Use this checklist to execute and validate the Cutter & Buck automation setup in one focused working session.

## Session Goal
Configure SupplyMaster so approved Cutter & Buck pre-decorated SKUs import correctly into Shopify Admin with validated pricing, inventory, and order-flow readiness.

## Prerequisites
- [ ] Access to Shopify Admin and SupplyMaster
- [ ] Confirmed pre-decorated Torrey Pines SKU list from Cutter & Buck
- [ ] PromoStandards API credentials for Cutter & Buck
- [ ] Target Shopify location selected for inventory sync

## Phase 1: Supplier Configuration (20-30 min)
1. Open SupplyMaster -> Manage Suppliers -> Cutter & Buck supplier.
2. Verify Inventory Settings:
- [ ] Shopify location is correct
- [ ] Inventory Adjustment Quantity = 5
3. Verify Product Settings:
- [ ] No sales channels assigned for raw imports
4. Verify Order Settings:
- [ ] Order Sync = Manually Fulfill Orders
- [ ] PromoStandards username/password entered
- [ ] Shipping Carrier = UPS
- [ ] Shipping Service = GRND PREPAID (or approved equivalent)
- [ ] Blind Ship = Yes

Pass check:
- [ ] Supplier saves with no validation errors

## Phase 2: Match Fields Configuration (25-40 min)
In Edit Supplier -> Product Settings -> Match Fields:

Required mappings:
- [ ] Title -> Title
  Modifier:
  Torrey Pines {{ title }}
- [ ] descriptionHtml -> Description (HTML)
- [ ] vendor or brandName -> Vendor
- [ ] category -> Tags
- [ ] productType -> Product Type
- [ ] sku -> Variant SKU (no modifier)
- [ ] barcode -> Barcode
- [ ] cost -> Variant Price
  Modifier:

```liquid
{% assign p = variant.cost %}
{% if p <= 30 %}{{ p | times: 2.2 | round: 2 }}
{% elsif p <= 70 %}{{ p | times: 1.9 | round: 2 }}
{% elsif p <= 120 %}{{ p | times: 1.7 | round: 2 }}
{% else %}{{ p | times: 1.5 | round: 2 }}
{% endif %}
```

- [ ] msrp -> Compare At Price
- [ ] availableQuantity -> Inventory
- [ ] weight -> Weight
  Modifier:

```liquid
{% if variant.weight == 0 %}0.35{% else %}{{ variant.weight }}{% endif %}
```

Optional (AI+ enabled):
- [ ] AI_shopifyProductCategoryId -> Category
- [ ] AI_tags -> Tags
- [ ] AI_seoTitle -> SEO Title
- [ ] AI_seoDescription -> SEO Description

Pass check:
- [ ] Preview output validates for 3 sample variants
- [ ] SKU mapping is unmodified

## Phase 3: Filter Setup (10-20 min)
In Products for Import -> Edit Filters:
- [ ] Product filter: Style Number (or Supplier Product Id) = Equal To Any = 1-3 confirmed pre-decorated test SKUs
- [ ] Variant filter for excluded sizes (if needed)

Pass check:
- [ ] Preview list shows only intended products

## Phase 4: Test Import + QA Gate A (25-45 min)
1. Run import for test SKUs.
2. In Shopify Admin validate each imported product:
- [ ] Title prefixed with Torrey Pines
- [ ] Description populated
- [ ] Variant color/size structure correct
- [ ] SKU/barcode populated
- [ ] Price reflects cost-based formula (not raw MSRP)
- [ ] Compare At Price populated from MSRP
- [ ] Product Type/Tags populated
- [ ] Inventory present at intended location
- [ ] Product remains hidden from storefront channels until approved

Gate A decision:
- [ ] PASS -> move to pilot scope
- [ ] FAIL -> fix mapping/filter, re-import test set

## Phase 5: Pilot Scope + Auto Sync (15-30 min)
Expand filter to approved pilot SKU list, then configure Automatic Sync:
- [ ] Sync Frequency = Daily
- [ ] Update Settings = All Fields Except Images
- [ ] Auto Create = No New Variants on Existing Products
- [ ] Action on Unavailable Products = Archive Products
- [ ] Auto Import toggle = ON

Pass check:
- [ ] First pilot sync completes successfully
- [ ] No unexpected variants/products created

## Phase 6: Order Flow Validation (ongoing, first 5-10 orders)
Keep Order Sync as manual initially and validate order behavior:
- [ ] Orders appear in SupplyMaster Orders tab
- [ ] PO details map to correct supplier SKUs
- [ ] Shipping defaults are correct
- [ ] No supplier rejection due to credential/SKU issues

Promotion decision:
- [ ] PASS after stable validation -> set Order Sync = Automatically Fulfill Orders
- [ ] HOLD if any mismatch -> continue manual mode and resolve root cause

## Rollback Plan (Use If Critical Errors Found)
- [ ] Narrow filters back to test SKUs only
- [ ] Set Order Sync back to Manual (or Disabled for hard stop)
- [ ] Correct mapping formulas
- [ ] Re-import test subset
- [ ] Re-validate Gate A before restoring pilot/full scope

## End-of-Session Deliverables
- [ ] Updated mapping snapshot documented
- [ ] Current filter snapshot saved in Filter History
- [ ] Gate status recorded (A, Pilot)
- [ ] Open issues list captured for next session
