from django.db import migrations


def seed_default_coupon(apps, schema_editor):
	Coupon = apps.get_model('landing', 'Coupon')
	Coupon.objects.update_or_create(
		code='KEEPERATHOMEDESIGNS15',
		defaults={
			'badge': 'Top Value Deal',
			'title': '15% Off Sitewide Orders',
			'details': 'A sitewide offer that works across starter kits, bundles, and single-bag purchases.',
			'best_for': 'All orders, starter kits & subscriptions',
			'success': '100% Success Rate (Tested Today)',
			'price_note': '$38.25 final price',
			'sort_order': 0,
			'is_active': True,
		},
	)


def unseed_default_coupon(apps, schema_editor):
	Coupon = apps.get_model('landing', 'Coupon')
	Coupon.objects.filter(code='KEEPERATHOMEDESIGNS15').delete()


class Migration(migrations.Migration):

	dependencies = [
		('landing', '0001_initial'),
	]

	operations = [
		migrations.RunPython(seed_default_coupon, unseed_default_coupon),
	]