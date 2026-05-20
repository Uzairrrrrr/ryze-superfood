from django.contrib import admin
from import_export.admin import ImportExportModelAdmin

from .models import Coupon, Review


@admin.action(description='Mark selected coupons as active')
def mark_coupons_active(modeladmin, request, queryset):
	queryset.update(is_active=True)


@admin.action(description='Mark selected coupons as inactive')
def mark_coupons_inactive(modeladmin, request, queryset):
	queryset.update(is_active=False)


@admin.action(description='Approve selected reviews')
def approve_reviews(modeladmin, request, queryset):
	queryset.update(is_active=True)


@admin.action(description='Deactivate selected reviews')
def deactivate_reviews(modeladmin, request, queryset):
	queryset.update(is_active=False)


@admin.register(Coupon)
class CouponAdmin(ImportExportModelAdmin):
	list_display = ('code', 'title', 'badge', 'sort_order', 'is_active', 'created_at')
	list_filter = ('is_active', 'badge')
	search_fields = ('code', 'title', 'details', 'best_for')
	ordering = ('sort_order', '-created_at')
	actions = [mark_coupons_active, mark_coupons_inactive]


@admin.register(Review)
class ReviewAdmin(ImportExportModelAdmin):
	list_display = ('name', 'title', 'rating', 'is_active', 'created_at')
	list_filter = ('is_active', 'rating')
	search_fields = ('name', 'title', 'copy')
	actions = [approve_reviews, deactivate_reviews]
