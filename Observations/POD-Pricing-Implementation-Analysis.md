# POD Pricing Implementation Analysis — SupplyMaster

**Date:** 2026-07-06  
**Context:** Analysis of print-on-demand (POD) fulfillment process requirements vs. current SupplyMaster implementation

---

## Executive Summary

This document captures the gap analysis between the required POD product pricing workflow and the current capabilities of SupplyMaster's Match Fields / Liquid formula system. The analysis identifies 6 implementation issues that prevent the required retail pricing logic from being automated during import.

**Key Finding:** The current SupplyMaster Liquid formula system cannot express the business rules required for POD product pricing (round-up-to-5-or-9, landed cost calculation, match-or-exceed target retail). A separate solution outside the standard Match Fields flow will be required.

---

## Background: Two Pricing Models

### Standard (Non-POD) Products
- Retail price determined by Golf Shop (GS) formula: (landed cost × 2) → round up to nearest 5 or 9
- Landed cost = base cost + (shipping cost ÷ items in order)
- Shipping per item ranges from $0.50–$2.00
- Example: $142 → $145; $147 → $149

### POD Products (Cutter & Buck Drop-Ship Program)
- CB provides `base+` wholesale price = base cost + $8.50 (embroidery + overhead)
- CB adds a fixed POD program cost (set by CB) to every POD product
- During Match Fields import, the retail price must be set to **equal or exceed** the GS retail price
- Example: CB base = $20 → base+ = $28.50; GS retail target = $49

---

## Current SupplyMaster Pricing Implementation

From `Match-Fields-Markup.md` and `Mapping Supplier Fields to Shopify.md`:

| Mapping | Source | Destination | Modifier |
|---------|--------|-------------|----------|
| 6 | `Source Variant Cost` | `Shopify Variant Price` | `{{ variant.cost \| times: 2 }}` |
| 7 | `Source Variant Cost` | `Shopify Variant Inventory Item Cost` | *(none)* |

From `Project-Overview-SupplyMaster-CutterBuck.md` (C&B tiered formula):

```liquid
{% assign p = variant.cost %}
{% if p <= 30 %}{{ p | times: 2.2 | round: 2 }}
{% elsif p <= 70 %}{{ p | times: 1.9 | round: 2 }}
{% elsif p <= 120 %}{{ p | times: 1.7 | round: 2 }}
{% else %}{{ p | times: 1.5 | round: 2 }}
{% endif %}
```

**Capabilities confirmed:**
- Multiplication, addition, division via `times`, `plus`, `divided_by`
- Rounding to N decimal places via `round: N`
- Conditional branching via `if`/`elsif`/`else`
- Fallback chains via `default` filter

**Capabilities NOT available:**
- Custom rounding rules (e.g., "round up to nearest number ending in 5 or 9")
- Cross-product lookups (comparing one product's price to another's retail target)
- Order-level calculations (shipping ÷ item count at fulfillment time)

---

## Issues Identified

### Issue 1: "Round Up to Nearest 5 or 9" Rule Cannot Be Implemented

**Business Rule:** After doubling the landed cost, round the result so the final digit is 5 or 9.

**Why It Fails:** Liquid's `round` filter rounds to a specified number of decimal places (e.g., `round: 2` → two decimals). There is no filter or combination of filters that produces "round up to nearest X5 or X9."

**Example Failure:**
- Input: $71 (landed cost)
- Expected: $142 → $145 (round up to 5)
- Liquid can produce: `{{ 71 | times: 2 | round: 0 }}` → 142
- No Liquid expression yields 145

**Impact:** POD product prices will not match GS in-store pricing, creating brand inconsistency.

---

### Issue 2: Landed Cost Calculation Is Not Supported

**Business Rule:** Landed cost = base cost + (shipping ÷ items in order)

**Why It Fails:** 
- SupplyMaster receives a single `cost` field per variant from the supplier
- There is no mechanism to inject order-level shipping data into the product cost at import time
- The per-item shipping range ($0.50–$2) varies by order size and cannot be known at catalog import

**Impact:** Retail prices cannot reflect true landed cost; margins will be inconsistent or underestimated.

---

### Issue 3: No Mechanism to "Match or Exceed" a Target Retail Price

**Business Rule:** During Match Fields, the calculated POD price must be ≥ GS retail price for that product.

**Why It Fails:**
- Liquid formulas operate on a single product's source fields
- There is no way to reference the GS retail price for the same product (unless it is also a supplier field)
- There is no comparison operator that adjusts the result upward if it falls short of a target

**Impact:** A POD product might import at $45 when GS retails it at $49, undercutting the established price.

---

### Issue 4: Single Supplier Connection Cannot Handle Two Pricing Models

**Current Architecture:** One C&B supplier connection with one set of Match Fields rules applies to all imported products.

**Conflict:** POD products require different pricing logic than standard C&B products:
- Standard: tiered margin on `cost`
- POD: markup on `base+` to match/exceed GS retail

**Workarounds and Trade-offs:**

| Option | Pros | Cons |
|--------|------|------|
| Create second C&B supplier connection | Separate Match Fields per group | Duplicate filters, double sync overhead, risk of SKU collision |
| Manually separate POD products into distinct filter | No new connections | High maintenance, easy to miss products |
| Accept single pricing model for all C&B | Simple | Violates requirement for POD-specific pricing |

**Impact:** Operational complexity or pricing errors are unavoidable without architectural changes.

---

### Issue 5: "Base+" Cost Field from CB Is Not a Standard Supplier Field

**From `Available Supplier Data Fields.md` (Cutter & Buck section):**

Variant-level fields include: `cost`, `msrp`, `dozensPrice`, `casePrice`, `mapPricing`

There is no documented field for `base+` (base + $8.50 embroidery/overhead).

**Implication:** Either:
- CB must expose `base+` as a distinct field in their feed, or
- The Match Fields formula must hardcode the $8.50 addition: `{{ variant.cost | plus: 8.50 }}`

If the latter, the $8.50 becomes a magic number in the formula that must be maintained if CB changes the embroidery charge.

**Impact:** Formula brittleness; risk of pricing drift if the embroidery charge changes.

---

### Issue 6: No Field Exists for the Fixed POD Program Cost

**Requirement:** "That fixed program cost is set by CB and applied to the base price of every POD product prior to importing into SA via SM."

**Problem:** This fixed fee is not part of the standard supplier data feed. It would need to be:
- Hardcoded into every POD product's pricing formula (maintenance burden)
- Stored in a custom metafield or configuration that the formula references (not currently supported)
- Applied outside SupplyMaster entirely (manual step or external automation)

**Impact:** If the POD program fee changes, all affected formulas must be updated manually.

---

## Process Comparison: Setting Retail Price During Match Fields

### Current Process (Standard Products)

1. Navigate to **Edit Supplier > Product Settings > Match Fields**
2. Locate the `Variant Price` row
3. Click **Modify** and enter a Liquid formula (e.g., `{{ variant.cost | times: 2 }}`)
4. Click **Preview** to test against sample supplier data
5. Save Supplier
6. On next import/sync, the formula runs for every variant and writes the result to Shopify's `Variant Price` field

### Required POD Process (Not Currently Supported)

1. CB sends `base+` cost (or SupplyMaster calculates it from `cost` + $8.50 + program fee)
2. Match Fields formula must:
   - a. Start from `base+` cost
   - b. Apply a markup multiplier
   - c. Compare result to GS retail price (or calculate GS retail from landed cost)
   - d. Ensure final price ≥ GS retail (adjust upward if needed)
   - e. Round to nearest 5 or 9
3. Result is written to Shopify on import

**Gap:** Steps 2c–2e require logic that Liquid formulas cannot express.

---

## Scenarios When POD Products Are Offered for Sale

| Scenario | What Happens | Risk Level |
|----------|--------------|------------|
| POD product imports with price below GS retail | Customer sees $45 online, $49 in Golf Shop | **High** — brand inconsistency, customer confusion |
| CB changes the fixed program fee | All POD formulas must be manually updated | **High** — pricing drift, margin erosion |
| A POD product has no GS equivalent | No target retail price exists to match | **Medium** — formula fails or defaults incorrectly |
| Shipping cost per item varies by order size | Landed cost cannot be accurately calculated per product | **Medium** — inconsistent margins |
| POD and non-POD C&B products share a supplier connection | One pricing formula applies to both | **High** — wrong prices on one group |
| CB stops offering a POD SKU | Product archives automatically (per current settings) | **Low** — lost sales if not caught |
| Customer orders POD product | PromoStandards PO submits to CB, CB blind-ships | **Low** — works correctly if SKU mapping is accurate |
| GS retail price changes (seasonal/promotional) | POD price in Shopify is now out of sync | **Medium** — manual correction required |

---

## Clarifying Questions (Unanswered as of 2026-07-06)

1. **How is the fixed POD program cost from CB communicated?** Is it a separate data field in the CB feed, a static value you maintain manually, or something else?

2. **Is the Golf Shop retail price ($49 in the example) available as a data field from CB, or must it be calculated using the landed cost formula?**

3. **For the landed cost calculation (shipping ÷ items):** Is this a per-order calculation that happens at fulfillment time, or a fixed per-item shipping estimate that should be baked into the product cost before markup?

4. **Will POD products be imported through the same Cutter & Buck supplier connection as standard C&B products, or will they require a separate connection?**

5. **When you say "during the match fields process the base+ cost needs to be marked up in such a way as to equal or exceed the retail price" — is the intent that the formula should calculate a price that is guaranteed to be ≥ GS retail, or that a human will review and adjust after import?**

6. **Does CB provide a distinct `base+` wholesale price field for POD products, or do you need to construct it from `cost` + $8.50 + program fee?**

---

## Recommended Next Steps

1. **Answer clarifying questions** (see above) to determine the exact data inputs available.
2. **Evaluate architectural options:**
   - Separate C&B supplier connection for POD products
   - External pricing automation (Shopify Flow, custom script, or third-party app) to post-process prices after import
   - Request CB to expose `base+` and program fee as distinct fields
3. **Prototype a workaround** for the round-up-to-5-or-9 rule (e.g., a lookup table or external calculation step).
4. **Document the final POD pricing policy** as a reference for any manual overrides or future automation.

---

## References

- `Match-Fields-Markup.md` — Current field mappings and pricing formula
- `Mapping Supplier Fields to Shopify.md` — How Match Fields works, Modify button, Liquid editor
- `Customizing Fields with Liquid Formulas.md` — Full Liquid syntax reference and pricing examples
- `Available Supplier Data Fields.md` — C&B field list (no `base+` field documented)
- `Project-Overview-SupplyMaster-CutterBuck.md` — C&B tiered pricing formula, supplier connection architecture
- `FAQ_ Field Mapping, Pricing & Inventory.md` — Pricing sync behavior, metafield limitations

---

*This document is archived for future reference. Questions will be answered in a subsequent session before implementation planning resumes.*