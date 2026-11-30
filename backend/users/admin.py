from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
	ContactMessage,
	Conversation,
	ConversationMessage,
	Favorite,
	Property,
	User,
)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
	fieldsets = UserAdmin.fieldsets + (("Profile", {"fields": ("phone", "role")}),)
	add_fieldsets = UserAdmin.add_fieldsets + (("Profile", {"fields": ("email", "phone", "role")}),)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
	list_display = ("subject", "name", "email", "created_at")
	search_fields = ("subject", "name", "email", "message")
	readonly_fields = ("created_at",)


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
	list_display = ("title", "city", "monthly_rent", "bedrooms", "is_published", "is_demo")
	list_filter = ("is_published", "property_type", "city", "is_demo")
	search_fields = ("title", "city", "address", "description")
	readonly_fields = ("created_at", "updated_at")

	def save_model(self, request, obj, form, change):
		if not obj.status:
			obj.status = Property.Status.PUBLISHED
		obj.is_published = obj.status == Property.Status.PUBLISHED
		super().save_model(request, obj, form, change)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
	list_display = ("user", "property", "created_at")
	list_filter = ("created_at",)
	search_fields = ("user__username", "property__title")
	readonly_fields = ("created_at",)


class ConversationMessageInline(admin.TabularInline):
	model = ConversationMessage
	extra = 0
	readonly_fields = ("sender", "body", "created_at")
	can_delete = False


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
	list_display = ("property", "client", "landlord", "updated_at")
	search_fields = ("property__title", "client__username", "landlord__username")
	readonly_fields = ("created_at", "updated_at")
	inlines = (ConversationMessageInline,)


@admin.register(ConversationMessage)
class ConversationMessageAdmin(admin.ModelAdmin):
	list_display = ("conversation", "sender", "is_read", "created_at")
	search_fields = ("body", "sender__username", "conversation__property__title")
	readonly_fields = ("created_at",)
