from django.db import migrations, models


def seed_coupon_discount_label(apps, schema_editor):
	Coupon = apps.get_model('landing', 'Coupon')
	Coupon.objects.filter(code='KEEPERATHOMEDESIGNS15').update(discount_label='15% OFF')


class Migration(migrations.Migration):

	dependencies = [
		('landing', '0002_seed_default_coupon'),
	]

	operations = [
		migrations.AddField(
			model_name='coupon',
			name='discount_label',
			field=models.CharField(default='15% OFF', max_length=32),
		),
		migrations.RunPython(seed_coupon_discount_label, migrations.RunPython.noop),
	]