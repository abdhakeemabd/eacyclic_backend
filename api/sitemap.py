"""
Dynamic Product & Category Sitemap Generator

Endpoint: GET /api/sitemap-products/
Returns a clean XML sitemap containing all active real products (with image tags)
and normalized categories for Google discovery and indexing.
"""
from datetime import datetime
from urllib.parse import quote
from xml.sax.saxutils import escape

from django.http import HttpResponse
from .models import Product

SITE_URL = 'https://eacyclic.com'

TEST_NAMES = {'test', '12', 'demo'}
TEST_CATEGORIES = {'test', '1111', 'demo'}

CATEGORY_ALIASES = {
    'toys': 'Kids & Toys',
    'toy': 'Kids & Toys',
    'kids toys': 'Kids & Toys',
    'kids and toys': 'Kids & Toys',
    'appliances': 'Home Appliances',
}


def normalize_category(raw: str) -> str:
    cleaned = (raw or '').strip()
    if not cleaned:
        return ''
    return CATEGORY_ALIASES.get(cleaned.lower(), cleaned)


def slugify_category(cat: str) -> str:
    import re
    s = (cat or '').lower().strip()
    s = s.replace('&', 'and')
    s = re.sub(r'[^a-z0-9]+', '-', s)
    return s.strip('-')


def sitemap_products_view(request):
    products = Product.objects.filter(isActive=True).order_by('-created_at')
    today = datetime.now().strftime('%Y-%m-%d')

    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
    ]

    seen_categories = set()

    for product in products:
        name = (product.name or '').strip()
        raw_cat = (product.category or '').strip()
        if not name or name.lower() in TEST_NAMES or raw_cat.lower() in TEST_CATEGORIES:
            continue

        norm_cat = normalize_category(raw_cat)
        if norm_cat:
            seen_categories.add(norm_cat)

        lastmod = product.created_at.strftime('%Y-%m-%d') if product.created_at else today
        display_name = name.replace('Loundry', 'Laundry').replace('loundry', 'laundry')
        img_url = (product.image_url or '').strip()

        xml_lines += [
            '  <url>',
            f'    <loc>{SITE_URL}/product-view/{product.id}</loc>',
            f'    <lastmod>{lastmod}</lastmod>',
            '    <changefreq>weekly</changefreq>',
            '    <priority>0.80</priority>',
        ]

        if img_url.startswith('http://') or img_url.startswith('https://'):
            xml_lines += [
                '    <image:image>',
                f'      <image:loc>{escape(img_url)}</image:loc>',
                f'      <image:title>{escape(display_name)}</image:title>',
                '    </image:image>',
            ]

        xml_lines.append('  </url>')

    for cat in sorted(seen_categories):
        slug = slugify_category(cat)
        if slug:
            xml_lines += [
                '  <url>',
                f'    <loc>{SITE_URL}/category/{quote(slug)}</loc>',
                f'    <lastmod>{today}</lastmod>',
                '    <changefreq>weekly</changefreq>',
                '    <priority>0.85</priority>',
                '  </url>',
            ]

    xml_lines.append('</urlset>')

    response = HttpResponse('\n'.join(xml_lines), content_type='application/xml')
    response['Cache-Control'] = 'public, max-age=1800, stale-while-revalidate=3600'
    return response
