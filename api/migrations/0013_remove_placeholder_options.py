"""
Remove the size/colour options that seed_variants.py stamped on every product by category
(e.g. 50/100/200 ml on a 10 ml perfume, or "Set of 6" at the price of one chair).

Only values that exactly match what the script wrote are cleared. Options edited by hand,
and products whose options have different prices (the upholstered bed), are left alone.
"""
from django.db import migrations

PLACEHOLDER_SIZES = [
    ['Standard', 'Deluxe Edition'],
    ['Standard Edition', 'Deluxe Edition'],
    ['6.25 x 5 ft', '6.25 x 6 ft', '6.25 x 4 ft'],
    ['4-Seater (4.5 x 3 ft)', '6-Seater (6 x 3.5 ft)', '8-Seater (7.5 x 4 ft)'],
    ['Single Chair', 'Set of 2', 'Set of 4', 'Set of 6'],
    ['2-Door', '3-Door', '4-Door'],
    ['Standard', 'Compact', 'Large'],
    ['Size 12', 'Size 14', 'Size 16', 'Size 18', 'Size 20'],
    ['50 ml', '100 ml', '200 ml'],
    ['100g', '250g', '500g', '1 Kg'],
    ['Single Pack', 'Pack of 3 (Value)', 'Pack of 5 (Family)'],
]

PLACEHOLDER_COLORS = [
    ['Classic', 'Premium'],
    ['Classic', 'Special Edition'],
    ['Akeshya Wood', 'Teak Wood', 'Walnut Finish'],
    ['Solid Teak', 'Akeshya Wood', 'Dark Walnut'],
    ['Red', 'Green', 'Blue', 'Violet', 'Orange', 'Black', 'White'],
    ['Panchaloha Gold', 'Antique Copper', 'Rose Gold'],
    ['Eau de Parfum', 'Intense Oud', 'Fresh Citrus'],
    ['Original Traditional', 'Spicy Extra', 'Mild Classic'],
    ['Classic Original', 'Herbal Gold', 'Aloe Fresh'],
]


def has_priced_options(product):
    prices = {str(v.get('price')) for v in (product.variants or []) if isinstance(v, dict)}
    return len(prices) > 1


def remove_placeholder_options(apps, schema_editor):
    Product = apps.get_model('api', 'Product')
    for product in Product.objects.order_by('id'):
        if has_priced_options(product):
            continue
        clear_sizes = product.sizes in PLACEHOLDER_SIZES
        clear_colors = product.colors in PLACEHOLDER_COLORS
        if not (clear_sizes or clear_colors):
            continue
        if clear_sizes:
            product.sizes = []
        if clear_colors:
            product.colors = []
        # The size/colour price matrix was generated from the lists being removed.
        # Clothing keeps its sizes, which are selectable without a matrix.
        product.variants = []
        product.save(update_fields=['sizes', 'colors', 'variants'])


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0012_product_seller_origin'),
    ]

    operations = [
        migrations.RunPython(remove_placeholder_options, migrations.RunPython.noop),
    ]
