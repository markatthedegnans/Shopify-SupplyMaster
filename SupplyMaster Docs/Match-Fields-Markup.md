# Match Fields Markup

**Description:** Field mappings from Supplier Source to Shopify target fields

---

## Field Mappings

| # | Source Field | → | Shopify Field | Modification/Formula |
|---|--------------|---|---------------|---------------------|
| 1 | `Source Title` | → | `Shopify Title` | *(none)* |
| 2 | `Source Description Html` | → | `Shopify Description Html` | *(none)* |
| 3 | `Source Vendor` | → | `Shopify Vendor` | *(none)* |
| 4 | `Source Variant Sku` | → | `Shopify Variant Sku` | *(none)* |
| 5 | `Source Variant Barcode` | → | `Shopify Variant Barcode` | *(none)* |
| 6 | `Source Variant Cost` | → | `Shopify Variant Price` | `{{ variant.cost \| times: 2 }}` |
| 7 | `Source Variant Cost` | → | `Shopify Variant Inventory Item Cost` | *(none)* |
| 8 | `Source Supplier Product Id` | → | `Shopify Tags` | *(none)* |
| 9 | `Source AI* Tags` | → | `Shopify Tags` | `{{ ai_tags \| join: ", " }}` |
| 10 | `Source AI* Sub Category` | → | `Shopify Product Type` | `{{ ai_subCategory }}` |

---

## Notes

- **Mappings 6 & 7:** Both map from `Source Variant Cost` but target different Shopify fields (Price vs Inventory Item Cost)
- **Mappings 8 & 9:** Both map to `Shopify Tags` from different sources (Supplier Product Id and AI Tags)
- **Formulas:** Use Liquid template syntax for transformations
  - `times: 2` — doubles the cost value for pricing
  - `join: ", "` — joins array elements with comma separator
- **AI* Fields:** Prefixed with `AI*` indicating AI-enriched data fields

---

*Generated from Match Fields screenshot - SupplyMaster field mapping configuration*