# SupplyMaster Field to Shopify Field Reference

This document is a practical mapping reference for SupplyMaster Match Fields. It shows the common source-field patterns used in SupplyMaster and the Shopify destination fields they map to. It is intended for setup, QA, and print-friendly reference.

## 1) How Match Fields works

SupplyMaster reads supplier data from the source field list and writes it into Shopify destination fields. The workflow is:

1. Supplier source field is selected in Match Fields.
2. Optional Liquid modifier transforms the value.
3. Result is written to the Shopify destination field.

Examples:

- `title` -> `Product title`
- `brandName` -> `Vendor`
- `sku` -> `Variant SKU`
- `cost` -> `Cost of goods` or pricing calculation field
- `AI_cleanTitle` -> `Title`

Important rules:

- Do not apply a modifier to `sku`.
- Use `variant.` when referencing variant-level fields in a Liquid modifier.
- Use product-level source fields for product fields and variant-level source fields for variant fields.

---

## 2) Common source field categories

### Product-level fields

These apply to the whole product rather than a single variant.

Common examples:

- `title`
- `descriptionHtml`
- `vendor`
- `brandName`
- `category`
- `handle`
- `productType`
- `AI_cleanTitle`
- `AI_seoTitle`
- `AI_tags`
- `AI_material`

Typical Shopify destinations:

- Product title
- Product description
- Vendor
- Product type
- Tags
- Handle
- Product category / collections support

### Variant-level fields

These are per size/color/variant and are usually used for variant mapping.

Common examples:

- `sku`
- `color`
- `size`
- `weight`
- `cost`
- `msrp`
- `availableQuantity`
- `piecePrice`
- `casePrice`
- `countryOfOrigin`

Typical Shopify destinations:

- Variant SKU
- Variant price
- Cost field
- Inventory quantity
- Variant weight
- Barcode
- Variant metafields
- Inventory country of origin

---

## 3) Common field mapping patterns

| SupplyMaster source field | Shopify destination            | Common modifier                    | Typical use                 |
| ------------------------- | ------------------------------ | ---------------------------------- | --------------------------- | ---------------- | --------------------------------- | ------------------------ |
| `title`                   | Product title                  | none                               | Display product name        |
| `descriptionHtml`         | Product description            | none                               | Product copy                |
| `brandName`               | Vendor                         | none                               | Brand / vendor name         |
| `AI_cleanTitle`           | Title                          | none                               | Clean storefront title      |
| `AI_seoTitle`             | SEO title                      | none                               | SEO copy                    |
| `AI_tags`                 | Tags                           | none                               | Search and collection tags  |
| `AI_material`             | Product metafield or tags      | none                               | Material / content metadata |
| `sku`                     | Variant SKU                    | none                               | Match field / SKU integrity |
| `cost`                    | Variant price / cost field     | `{{ variant.cost                   | times: 2.2222               | round: 2 }}`     | Retail price based on margin goal |
| `piecePrice`              | Variant price                  | `{{ variant.piecePrice             | times: 1.5                  | round: 2 }}`     | Price markup                      |
| `salePrice`               | Variant price                  | `{{ variant.salePrice              | times: 1.5                  | plus: 22         | round: 2 }}`                      | Sale-price based pricing |
| `availableQuantity`       | Inventory quantity             | none                               | Stock sync                  |
| `weight`                  | Variant weight                 | `{{ variant.weight }}` or fallback | Shipping metadata           |
| `countryOfOrigin`         | Variant country of origin      | `{{ variant.countryOfOrigin        | slice: 0, 2 }}`             | ISO country code |
| `primaryImageURL`         | Product image or variant image | none                               | Product imagery             |
| `colorSwatchImageURL`     | Variant swatch image           | none                               | Color selection imagery     |

---

## 4) Common SupplyMaster source fields by type

### Product fields often used in Match Fields

- `title`
- `descriptionHtml`
- `brandName`
- `vendor`
- `category`
- `productType`
- `handle`
- `productDescription`
- `styleNumber`
- `styleName`
- `supplierProductId`
- `AI_cleanTitle`
- `AI_seoTitle`
- `AI_tags`
- `AI_material`
- `AI_gender`

### Variant fields often used in Match Fields

- `sku`
- `color`
- `size`
- `weight`
- `cost`
- `msrp`
- `piecePrice`
- `salePrice`
- `casePrice`
- `availableQuantity`
- `inventoryQty`
- `inventoryQuantities`
- `countryOfOrigin`
- `primaryImageURL`
- `image1`
- `image2`
- `image3`
- `colorSwatchImageURL`
- `barcode`

---

## 5) Typical Shopify destinations used in this workflow

| Shopify destination | Typical source field                      | Example                               |
| ------------------- | ----------------------------------------- | ------------------------------------- | --------------- | ------------ |
| Product title       | `title` or `AI_cleanTitle`                | `Drytec Performance Polo`             |
| Product description | `descriptionHtml` or `AI_longDescription` | Long product copy                     |
| Vendor              | `brandName` or `vendor`                   | `Cutter & Buck`                       |
| Product type        | `productType` or `category`               | `Apparel`                             |
| Tags                | `AI_tags`                                 | `golf, performance, moisture-wicking` |
| Variant SKU         | `sku`                                     | `CB-1042-RED-M`                       |
| Variant price       | `cost` or `piecePrice` with modifier      | `{{ variant.cost                      | times: 2.2222   | round: 2 }}` |
| Cost field          | `cost`                                    | `55.00`                               |
| Inventory quantity  | `availableQuantity` / `inventoryQty`      | `42`                                  |
| Weight              | `weight`                                  | `0.45`                                |
| Country of origin   | `countryOfOrigin` with modifier           | `{{ variant.countryOfOrigin           | slice: 0, 2 }}` |
| Product image       | `primaryImageURL`                         | URL to product image                  |
| Variant image       | `primaryImageURL` or `image1`             | Swatch or product image               |
| Variant metafield   | Supplier specific field                   | `custom.specs`                        |

---

## 6) Pricing formula pattern

For a target gross margin goal of $m$ percent:

$$
\text{Multiplier} = \frac{1}{1 - m/100}
$$

Example for 55% margin:

$$
\text{Multiplier} = \frac{1}{1 - 0.55} = 2.222...
$$

So a matching modifier is:

```liquid
{{ variant.cost | times: 2.2222 | round: 2 }}
```

If the actual source field is `piecePrice`, the equivalent pattern is:

```liquid
{{ variant.piecePrice | times: 2.2222 | round: 2 }}
```

---

## 7) Safe setup rules

- Keep `sku` as raw supplier value with no modifier.
- Use `variant.` prefix for variant fields in Liquid.
- Prefer `cost` or `piecePrice` as the pricing base when calculating retail price.
- Keep access to AI+ fields if enabled for enrichment and SEO support.
- Test formulas in Preview before saving.

---

## 8) Quick reference examples

### Example A: product title

Source field:

- `title`

Shopify destination:

- Product title

No modifier required.

### Example B: price based on margin

Source field:

- `cost`

Shopify destination:

- Variant price

Modifier:

```liquid
{{ variant.cost | times: 2.2222 | round: 2 }}
```

### Example C: product tags from AI+

Source field:

- `AI_tags`

Shopify destination:

- Tags

No modifier required.

### Example D: country code extraction

Source field:

- `countryOfOrigin`

Shopify destination:

- Country of Origin

Modifier:

```liquid
{{ variant.countryOfOrigin | slice: 0, 2 }}
```

---

## 9) Short version for implementation

If you need the shortest working field map:

- `title` -> Product title
- `descriptionHtml` -> Product description
- `brandName` or `vendor` -> Vendor
- `productType` or `category` -> Product type
- `sku` -> Variant SKU
- `cost` or `piecePrice` -> Variant price via margin modifier
- `availableQuantity` -> Inventory quantity
- `weight` -> Weight
- `primaryImageURL` -> Product image
- `AI_cleanTitle` -> Title enhancement
- `AI_tags` -> Tags

This is the core field set most commonly used when building a SupplyMaster supplier config.
