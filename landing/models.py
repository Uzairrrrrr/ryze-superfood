from django.db import models


class Coupon(models.Model):
	badge = models.CharField(max_length=64)
	discount_label = models.CharField(max_length=32, default='15% OFF')
	title = models.CharField(max_length=120)
	details = models.TextField()
	best_for = models.CharField(max_length=255)
	success = models.CharField(max_length=120)
	code = models.CharField(max_length=64, unique=True)
	price_note = models.CharField(max_length=120, blank=True)
	sort_order = models.PositiveIntegerField(default=0)
	is_active = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['sort_order', '-created_at']

	def __str__(self):
		return f'{self.code} — {self.title}'


class Review(models.Model):
	RATING_CHOICES = [(value, value) for value in range(1, 6)]

	name = models.CharField(max_length=80)
	title = models.CharField(max_length=140)
	copy = models.TextField()
	rating = models.PositiveSmallIntegerField(default=5, choices=RATING_CHOICES)
	is_active = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_at']

	def __str__(self):
		return f'{self.name} — {self.title}'

	@property
	def initial(self):
		return self.name[:1].upper() if self.name else '?'
