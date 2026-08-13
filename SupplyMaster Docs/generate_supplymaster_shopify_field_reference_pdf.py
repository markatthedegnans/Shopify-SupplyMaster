from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from pathlib import Path

out_path = Path(r'c:\Users\Mark\Dropbox\TP Tech Projects\Shopify\Shopify SupplyMaster\SupplyMaster Docs\SupplyMaster-Field-to-Shopify-Field-Reference.pdf')

styleSheet = getSampleStyleSheet()
styles = {
    'title': styleSheet['Title'],
    'h2': styleSheet['Heading2'],
    'body': styleSheet['BodyText'],
    'small': styleSheet['BodyText'],
}
styles['title'].fontSize = 20
styles['title'].leading = 24
styles['h2'].fontSize = 13
styles['h2'].textColor = colors.HexColor('#12375a')
styles['body'].fontSize = 8.5
styles['small'].fontSize = 7.5

story = []
story.append(Paragraph('SupplyMaster Field to Shopify Field Reference', styles['title']))
story.append(Paragraph('Print-ready reference for Match Fields setup and QA', styles['small']))
story.append(Spacer(1, 8))

story.append(Paragraph(
    'SupplyMaster reads supplier source fields and writes them into Shopify destination fields. Optional Liquid modifiers transform the value before it is written. The important setup rules are: use <b>variant.</b> for variant-level fields, do not apply a modifier to <b>sku</b>, and treat <b>cost</b> or <b>piecePrice</b> as the wholesale base when calculating retail price.',
    styles['body']
))
story.append(Spacer(1, 8))

# Section 1
story.append(Paragraph('1) Common source field categories', styles['h2']))
section1 = Table([
    ['Category', 'What it means', 'Typical examples'],
    ['Product-level', 'Applies to the whole product', 'title, descriptionHtml, vendor, brandName, category, AI_cleanTitle'],
    ['Variant-level', 'Applies to each size/color variant', 'sku, color, size, weight, cost, msrp, availableQuantity'],
], colWidths=[120, 200, 200])
section1.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eaf2fb')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('FONTSIZE', (0, 0), (-1, -1), 7.5),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('WORDWRAP', (0, 0), (-1, -1), 1),
]))
story.append(section1)
story.append(Spacer(1, 8))

# Section 2
story.append(Paragraph('2) Common mapping patterns', styles['h2']))
patterns = [
    ['SupplyMaster source field', 'Shopify destination', 'Common modifier', 'Typical use'],
    ['title', 'Product title', 'none', 'Display product name'],
    ['descriptionHtml', 'Product description', 'none', 'Product copy'],
    ['brandName', 'Vendor', 'none', 'Brand / vendor name'],
    ['AI_cleanTitle', 'Title', 'none', 'Clean storefront title'],
    ['AI_seoTitle', 'SEO title', 'none', 'SEO copy'],
    ['AI_tags', 'Tags', 'none', 'Search and collection tags'],
    ['sku', 'Variant SKU', 'none', 'Match logic and PO flow'],
    ['cost', 'Variant price / cost field', '{{ variant.cost | times: 2.2222 | round: 2 }}', 'Retail price based on margin goal'],
    ['piecePrice', 'Variant price', '{{ variant.piecePrice | times: 1.5 | round: 2 }}', 'Price markup'],
    ['salePrice', 'Variant price', '{{ variant.salePrice | times: 1.5 | plus: 22 | round: 2 }}', 'Sale-price formulas'],
    ['availableQuantity', 'Inventory quantity', 'none', 'Stock sync'],
    ['weight', 'Variant weight', '{{ variant.weight }}', 'Shipping metadata'],
    ['countryOfOrigin', 'Country of origin', '{{ variant.countryOfOrigin | slice: 0, 2 }}', 'ISO code'],
    ['primaryImageURL', 'Product image', 'none', 'Product imagery'],
]
pattern_table = Table(patterns, colWidths=[110, 105, 170, 115])
pattern_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eaf2fb')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('FONTSIZE', (0, 0), (-1, -1), 6.8),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('WORDWRAP', (0, 0), (-1, -1), 1),
]))
story.append(pattern_table)
story.append(Spacer(1, 8))

# Section 3
story.append(Paragraph('3) Common SupplyMaster source fields by type', styles['h2']))
source_lists = [
    ['Product fields often used', 'title, descriptionHtml, brandName, vendor, category, productType, handle, supplierProductId, AI_cleanTitle, AI_seoTitle, AI_tags, AI_material, AI_gender'],
    ['Variant fields often used', 'sku, color, size, weight, cost, msrp, piecePrice, salePrice, casePrice, availableQuantity, inventoryQty, countryOfOrigin, primaryImageURL, barcode, image1, image2, image3']
]
source_table = Table(source_lists, colWidths=[160, 360])
source_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eaf2fb')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('FONTSIZE', (0, 0), (-1, -1), 7.5),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('WORDWRAP', (0, 0), (-1, -1), 1),
]))
story.append(source_table)
story.append(Spacer(1, 8))

# Section 4
story.append(Paragraph('4) Typical Shopify destinations', styles['h2']))
shopify_dest = [
    ['Shopify destination', 'Typical source field', 'Example'],
    ['Product title', 'title or AI_cleanTitle', 'Drytec Performance Polo'],
    ['Product description', 'descriptionHtml or AI_longDescription', 'Long product copy'],
    ['Vendor', 'brandName or vendor', 'Cutter & Buck'],
    ['Product type', 'productType or category', 'Apparel'],
    ['Tags', 'AI_tags', 'golf, performance, moisture-wicking'],
    ['Variant SKU', 'sku', 'CB-1042-RED-M'],
    ['Variant price', 'cost or piecePrice with modifier', '{{ variant.cost | times: 2.2222 | round: 2 }}'],
    ['Cost field', 'cost', '55.00'],
    ['Inventory quantity', 'availableQuantity', '42'],
    ['Weight', 'weight', '0.45'],
    ['Country of origin', 'countryOfOrigin and slice filter', '{{ variant.countryOfOrigin | slice: 0, 2 }}'],
    ['Product image', 'primaryImageURL', 'URL to image'],
    ['Variant metafield', 'supplier field to metafield', 'custom.specs'],
]
shopify_table = Table(shopify_dest, colWidths=[120, 150, 190])
shopify_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eaf2fb')),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('FONTSIZE', (0, 0), (-1, -1), 7),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('WORDWRAP', (0, 0), (-1, -1), 1),
]))
story.append(shopify_table)
story.append(Spacer(1, 8))

# Section 5
story.append(Paragraph('5) Pricing formula pattern', styles['h2']))
story.append(Paragraph('For a target gross margin goal of m percent: multiplier = 1 / (1 - m / 100). Example for 55% margin: multiplier = 1 / (1 - 0.55) = 2.222...', styles['body']))
story.append(Paragraph('Modifier example: {{ variant.cost | times: 2.2222 | round: 2 }}. If cost = 55.00, retail = 122.22. Do not modify the sku field.', styles['body']))
story.append(Spacer(1, 8))

# Section 6
story.append(Paragraph('6) Safe setup rules', styles['h2']))
rules = [
    'Keep sku as raw supplier value with no modifier.',
    'Use variant. prefix for variant fields in Liquid.',
    'Prefer cost or piecePrice as the pricing base when calculating retail price.',
    'Keep AI+ fields enabled when needed for enrichment and SEO support.',
    'Test formulas in Preview before saving.',
]
for rule in rules:
    story.append(Paragraph('- ' + rule, styles['body']))

# Final quick list
story.append(Spacer(1, 8))
story.append(Paragraph('Quick reference implementation list', styles['h2']))
story.append(Paragraph('title -> Product title; descriptionHtml -> Product description; brandName or vendor -> Vendor; productType or category -> Product type; sku -> Variant SKU; cost or piecePrice -> Variant price via margin modifier; availableQuantity -> Inventory; weight -> Weight; primaryImageURL -> Product image; AI_cleanTitle -> Title enhancement; AI_tags -> Tags', styles['body']))

pdf = SimpleDocTemplate(str(out_path), pagesize=A4, leftMargin=20, rightMargin=20, topMargin=18, bottomMargin=18)
pdf.build(story)
print(f'PDF_CREATED {out_path}')
