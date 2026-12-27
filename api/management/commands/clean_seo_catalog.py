from django.core.management.base import BaseCommand
from api.models import Product

CATEGORY_MAP = {
    'toys': 'Kids & Toys',
    'toy': 'Kids & Toys',
    'kids toys': 'Kids & Toys',
    'kids and toys': 'Kids & Toys',
}


class Command(BaseCommand):
    help = 'Fix common SEO typos (e.g. Loundry Pods -> Laundry Pods) and normalize product categories (e.g. toys -> Kids & Toys).'

    def add_arguments(self, parser):
        parser.add_argument(
            '--apply',
            action='store_true',
            help='Persist changes to the database. Without this flag, runs in dry-run mode.',
        )

    def handle(self, *args, **options):
        apply_changes = options['apply']
        updated_count = 0

        for product in Product.objects.all().order_by('id'):
            changed_fields = []

            if product.name and ('loundry' in product.name.lower()):
                new_name = product.name.replace('Loundry', 'Laundry').replace('loundry', 'laundry')
                if new_name != product.name:
                    self.stdout.write(f'[#{product.id}] name: {product.name!r} -> {new_name!r}')
                    product.name = new_name
                    changed_fields.append('name')

            if product.description and ('loundry' in product.description.lower()):
                new_desc = product.description.replace('Loundry', 'Laundry').replace('loundry', 'laundry')
                if new_desc != product.description:
                    self.stdout.write(f'[#{product.id}] description typo fixed')
                    product.description = new_desc
                    changed_fields.append('description')

            raw_cat = (product.category or '').strip()
            mapped_cat = CATEGORY_MAP.get(raw_cat.lower())
            if mapped_cat and mapped_cat != raw_cat:
                self.stdout.write(f'[#{product.id}] category: {raw_cat!r} -> {mapped_cat!r}')
                product.category = mapped_cat
                changed_fields.append('category')

            if changed_fields:
                updated_count += 1
                if apply_changes:
                    product.save(update_fields=changed_fields)

        mode = 'APPLIED' if apply_changes else 'DRY-RUN'
        self.stdout.write(self.style.SUCCESS(f'[{mode}] {updated_count} product(s) processed.'))
