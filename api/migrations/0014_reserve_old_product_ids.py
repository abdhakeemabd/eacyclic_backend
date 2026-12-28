"""
New products start at ID 101 or later.

Links with IDs up to 85 were published by mistake and the storefront now redirects them
permanently (301, see next.config.mjs), so those numbers must never go to a new product.
"""
from django.db import migrations

LAST_RESERVED_ID = 100


def reserve_old_ids(apps, schema_editor):
    table = apps.get_model('api', 'Product')._meta.db_table
    connection = schema_editor.connection
    with connection.cursor() as cursor:
        if connection.vendor == 'postgresql':
            cursor.execute('SELECT pg_get_serial_sequence(%s, %s)', [table, 'id'])
            sequence = cursor.fetchone()[0]
            # nextval keeps a sequence that is already past the reserved range where it is.
            cursor.execute(
                'SELECT setval(%s::regclass, GREATEST(%s, nextval(%s::regclass)))',
                [sequence, LAST_RESERVED_ID, sequence],
            )
        elif connection.vendor == 'sqlite':
            cursor.execute('SELECT seq FROM sqlite_sequence WHERE name = %s', [table])
            row = cursor.fetchone()
            if row is None:
                cursor.execute(
                    'INSERT INTO sqlite_sequence (name, seq) VALUES (%s, %s)', [table, LAST_RESERVED_ID]
                )
            elif row[0] < LAST_RESERVED_ID:
                cursor.execute(
                    'UPDATE sqlite_sequence SET seq = %s WHERE name = %s', [LAST_RESERVED_ID, table]
                )


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0013_remove_placeholder_options'),
    ]

    operations = [
        migrations.RunPython(reserve_old_ids, migrations.RunPython.noop),
    ]
