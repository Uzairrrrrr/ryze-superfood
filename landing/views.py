from django.http import JsonResponse
from django.shortcuts import render

from .forms import ReviewForm
from .models import Coupon, Review


def _fallback_coupons():
	return [
		{
			'badge': 'Top Value Deal',
			'discount_label': '15% OFF',
			'title': '15% Off Sitewide Orders',
			'details': 'A sitewide offer that works across starter kits, bundles, and single-bag purchases.',
			'best_for': 'All orders, starter kits & subscriptions',
			'success': '100% Success Rate (Tested Today)',
			'code': 'KEEPERATHOMEDESIGNS15',
			'price_note': '$38.25 final price',
		},
	]


def _fallback_reviews():
	return [
		{
			'name': 'Sarah M.',
			'initial': 'S',
			'date': 'May 14, 2026',
			'title': 'No coffee jitters, wonderful clarity!',
			'copy': 'I swapped my afternoon espresso for this and the page’s tone feels calm, premium, and conversion-focused.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
		{
			'name': 'David K.',
			'initial': 'D',
			'date': 'May 08, 2026',
			'title': 'A strong fit for regular bloating concerns',
			'copy': 'After switching to RYZE daily, my digestion feels better and the coupon worked immediately at checkout.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
		{
			'name': 'Elena R.',
			'initial': 'E',
			'date': 'April 29, 2026',
			'title': 'Excellent focus booster',
			'copy': 'The taste is earthy, but mixing it with warm cashew milk makes it smoother and the focus stays high for hours.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
	]


def _static_reviews():
	return [
		{
			'name': 'Ali',
			'initial': 'A',
			'date': 'May 20, 2026',
			'title': 'Excellent',
			'copy': 'After switching to RYZE daily, my digestion feels better and the coupon worked immediately at checkout.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
		{
			'name': 'Sarah M.',
			'initial': 'S',
			'date': 'May 14, 2026',
			'title': 'No coffee jitters, wonderful clarity!',
			'copy': 'I swapped my afternoon espresso for this and the page’s tone feels calm, premium, and conversion-focused.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
		{
			'name': 'David K.',
			'initial': 'D',
			'date': 'May 08, 2026',
			'title': 'A strong fit for regular bloating concerns',
			'copy': 'After switching to RYZE daily, my digestion feels better and the coupon worked immediately at checkout.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
		{
			'name': 'Elena R.',
			'initial': 'E',
			'date': 'April 29, 2026',
			'title': 'Excellent focus booster',
			'copy': 'The taste is earthy, but mixing it with warm cashew milk makes it smoother and the focus stays high for hours.',
			'rating': 5,
			'helpful': 'Helpful (12)',
		},
	]


def _serialize_coupon(coupon):
	return {
		'badge': coupon.badge,
		'discount_label': coupon.discount_label,
		'title': coupon.title,
		'details': coupon.details,
		'best_for': coupon.best_for,
		'success': coupon.success,
		'code': coupon.code,
		'price_note': coupon.price_note,
	}

def _serialize_review(review):
	return {
		'name': review.name,
		'initial': review.initial,
		'date': review.created_at.strftime('%B %d, %Y'),
		'title': review.title,
		'copy': review.copy,
		'rating': review.rating,
		'helpful': 'Helpful (12)',
	}

def _build_reviews():
	review_rows = list(Review.objects.filter(is_active=True))
	if review_rows:
		active_reviews = [_serialize_review(review) for review in review_rows]
	else:
		active_reviews = _fallback_reviews()
	return _static_reviews() + active_reviews
def home(request):
	review_submitted = False
	if request.method == 'POST':
		form = ReviewForm(request.POST)
		if form.is_valid():
			review = form.save(commit=False)
			review.is_active = False
			review.save()
			if request.headers.get('x-requested-with') == 'XMLHttpRequest':
				return JsonResponse({'ok': True, 'message': 'Thanks. Your review was submitted and is awaiting approval.'})
			review_submitted = True
		if request.headers.get('x-requested-with') == 'XMLHttpRequest':
			return JsonResponse({'ok': False, 'errors': form.errors}, status=400)
	else:
		form = ReviewForm()

	coupon_rows = list(Coupon.objects.filter(is_active=True))
	if coupon_rows:
		best_code = coupon_rows[0].code
		coupons = [_serialize_coupon(coupon) for coupon in coupon_rows]
	else:
		best_code = 'KEEPERATHOMEDESIGNS15'
		coupons = _fallback_coupons()

	reviews = _build_reviews()

	context = {
		'best_code': best_code,
		'updated_label': 'Updated May 2026',
		'review_form': form,
		'review_submitted': review_submitted,
		'hero_stats': [
			{'label': 'Avg. Savings', 'value': '$15.00 / order'},
			{'label': 'Success Ratio', 'value': '99.2% Tested'},
			{'label': 'Added Bonuses', 'value': 'Wooden Spoon + Free Ship'},
			{'label': 'Last Check', 'value': 'Live Today'},
		],
		'coupons': coupons,
		'packages': [
			{
				'name': 'RYZE Starter Kit (30 Servings)',
				'price': '$38.25',
				'caption': 'One-time order with subscription opt-out',
				'featured': True,
			},
			{
				'name': 'Single 30-Serving Bag',
				'price': '$38.25',
				'caption': 'Perfect trial for first-time buyers',
				'featured': False,
			},
			{
				'name': 'Double 60-Serving Bundle',
				'price': '$68.00',
				'caption': 'Best for couples and repeat drinkers',
				'featured': False,
			},
		],
		'estimate_items': [
			('Regular Retail Price', '$45.00'),
			(f'Coupon Discount ({best_code})', '-$6.75'),
			('Acacia Handcrafted Spoon', 'FREE ($15 Value)'),
			('Standard Fast Shipping', 'FREE'),
		],
		'tabs': [
			{
				'title': 'What is RYZE?',
				'layout': 'benefits',
				'headline': 'Swap Jitters for Sustained Daily Focus with RYZE Superfoods',
				'copy': 'If you find yourself experiencing afternoon energy crashes, stomach bloating, or morning gut anxiety from standard drip coffee, RYZE Mushroom Coffee is designed to change your routine. Each container features an organic powerhouse selection of 6 functional mushrooms blended with Arabica beans for a smoother taste.',
				'cards': [
					{'title': 'Low-Caffeine Clarity', 'copy': 'Only 48mg of caffeine per cup. Helps you stay sharp without the sharpest coffee spikes.', 'dot': 'bg-amber-500'},
					{'title': 'Smooth Digestion', 'copy': 'Infused with prebiotics and anti-bloat mushroom strands for a calmer gut environment.', 'dot': 'bg-emerald-500'},
					{'title': '100% Organic Quality', 'copy': 'Sourced from certified organic domestic plantations with zero artificial additives or sugars.', 'dot': 'bg-blue-500'},
				],
				'callout': 'By purchasing via the official RYZE shop and applying the checked coupon, you secure the starter offer and a 30-day money-back guarantee.',
			},
			{
				'title': 'Inside the 6-Mushroom Blend',
				'layout': 'ingredients',
				'headline': 'Meet the Core 6 Adaptogens Inside Each Mug',
				'copy': 'Unlike chemical stimulants, functional mushrooms act as adaptogens, helping rebalance your body and support focus without the rough coffee crash.',
				'cards': [
					{'title': 'Cordyceps', 'copy': 'Boosts physical performance and cellular oxygen uptake to support natural energy.', 'badge': 'Natural Energy & Stamina'},
					{'title': "Lion's Mane", 'copy': 'Supports nerve growth factor (NGF) production for memory and executive function.', 'badge': 'Focus & Brain Power'},
					{'title': 'Reishi', 'copy': 'Regulates cortisol levels and promotes a calmer evening wind-down.', 'badge': 'Stress Relief & Immune System'},
					{'title': 'Turkey Tail', 'copy': 'Packed with prebiotics that feed beneficial gut bacteria and optimize metabolism.', 'badge': 'Gut Health & Digestion Support'},
					{'title': 'Shiitake', 'copy': 'Supports immune defense pathways and nourishes healthy skin cells.', 'badge': 'Skin Glow & Immune System'},
					{'title': 'King Trumpet', 'copy': 'An organic antioxidant powerhouse that helps fight oxidative stress.', 'badge': 'High-Level Cell Protection'},
				],
				'callout': 'This section should feel editorial and educational, like a premium guide rather than a sales form.',
			},
			{
				'title': 'RYZE vs. Traditional Coffee',
				'layout': 'comparison',
				'headline': 'How Traditional Beans Stack Up Against RYZE Coffee',
				'copy': 'Here is why thousands of professionals, athletes, and creatives are changing their mornings.',
				'table_headers': ['Performance Marker', 'RYZE Mushroom Coffee', 'Standard Drip Coffee', 'Commercial Energy Cans'],
				'table_rows': [
					['Caffeine content per cup', 'Low (48mg)', 'High (95mg - 150mg)', 'Excessive (160mg - 300mg)'],
					['Energy curve consistency', 'Sustained / Clean (No crash)', 'Spike & Crash (within 3 hours)', 'Jittery Peak & Crash'],
					['Gut & digestion reaction', 'Soothes bloating / Calms acid', 'Highly acidic, triggers heartburn', 'Launches synthetic sugars'],
					['Mental relief properties', 'Includes active Calm Adaptogens', 'Triggers physical nervousness', 'Can cause anxious racing heart'],
					['Special Gift includes', 'Acacia Wooden Spoon free', 'None', 'None'],
				],
				'callout': 'The comparison block should read like a trust-building reference card rather than a dense table.',
			},
			{
				'title': 'How to Apply Coupon Code',
				'layout': 'steps',
				'headline': 'How to Apply the RYZE Coupon Code in Checkout',
				'copy': 'Follow the same action path shown on the reference page so the promo flow feels guided and easy to complete.',
				'steps': [
					'Click the displayed code to copy it from the promo block.',
					'Open the official RYZE checkout page and choose a package.',
					'Paste the code into the discount field at checkout and apply it.',
					'Confirm the starter bonus and shipping details before paying.',
				],
				'callout': 'Keep this section simple and instructional so the visitor can complete checkout without friction.',
			},
		],
		'faq_tabs': [
			{'key': 'all', 'label': 'All Questions'},
			{'key': 'general', 'label': 'General Questions'},
			{'key': 'subscription', 'label': 'Subscription Questions'},
			{'key': 'shipping', 'label': 'Shipping Questions'},
		],
		'faqs': [
			{
				'group': 'general',
				'question': 'How do I apply the RYZE Mushroom Coffee coupon code?',
				'answer': 'Click the displayed code to copy it, open the official store, add your items, then paste the code into the discount box at checkout.',
				'open': True,
			},
			{
				'group': 'general',
				'question': 'Can I combine multiple discount codes on ryzesuperfoods.com?',
				'answer': 'The page should present one verified best code rather than stacking multiple promotions.',
				'open': False,
			},
			{
				'group': 'shipping',
				'question': 'How do I qualify for free shipping on RYZE products?',
				'answer': 'Show the shipping benefit directly in the offer stack and confirm it during checkout so it reads as part of the active promo.',
				'open': False,
			},
			{
				'group': 'subscription',
				'question': 'Am I locked into a RYZE subscription if I use a coupon?',
				'answer': 'Present the one-time order option beside the starter-kit package so the user sees that a coupon does not force a subscription.',
				'open': False,
			},
			{
				'group': 'subscription',
				'question': 'Does the free Acacia wood spoon come with one-time orders?',
				'answer': 'Mirror the reference by calling out the spoon bonus in the package estimate so the gift is obvious on first-time orders.',
				'open': False,
			},
			{
				'group': 'general',
				'question': 'What is RYZE’s return and refund policy or guarantee?',
				'answer': 'Keep the trust language short and clear, emphasizing the backed guarantee attached to the checked coupon offer.',
				'open': False,
			},
		],
		'reviews_meta': {
			'score': '4.9',
			'count': 'Based on 14,240+ verified buyer ratings',
		},
		'reviews': reviews,
	}
	return render(request, 'landing/index.html', context)
