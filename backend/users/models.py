from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import Q


class User(AbstractUser):
	class Role(models.TextChoices):
		CLIENT = "client", "Client"
		LANDLORD = "landlord", "Landlord"

	email = models.EmailField(unique=True)
	phone = models.CharField(max_length=30, blank=True)
	role = models.CharField(max_length=20, choices=Role.choices, default=Role.CLIENT)


class ContactMessage(models.Model):
	name = models.CharField(max_length=150)
	email = models.EmailField()
	subject = models.CharField(max_length=200)
	message = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ("-created_at",)

	def __str__(self):
		return f"{self.subject} — {self.name}"


class Property(models.Model):
	class Status(models.TextChoices):
		PUBLISHED = "published", "Published"
		DRAFT = "draft", "Draft"
		RENTED = "rented", "Rented"

	class PropertyType(models.TextChoices):
		APARTMENT = "apartment", "Apartment"
		HOUSE = "house", "House"
		VILLA = "villa", "Villa"
		STUDIO = "studio", "Studio"
		DUPLEX = "duplex", "Duplex"

	owner = models.ForeignKey(
		"users.User",
		on_delete=models.SET_NULL,
		related_name="properties",
		null=True,
		blank=True,
	)
	title = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	property_type = models.CharField(
		max_length=20,
		choices=PropertyType.choices,
		default=PropertyType.HOUSE,
	)
	city = models.CharField(max_length=100, db_index=True)
	address = models.CharField(max_length=255, blank=True)
	bedrooms = models.PositiveSmallIntegerField(default=1)
	bathrooms = models.PositiveSmallIntegerField(default=1)
	area_sqm = models.DecimalField(max_digits=8, decimal_places=2)
	monthly_rent = models.DecimalField(max_digits=10, decimal_places=2, db_index=True)
	photo = models.ImageField(upload_to="properties/", blank=True)
	is_published = models.BooleanField(default=False, db_index=True)
	status = models.CharField(
		max_length=20,
		choices=Status.choices,
		default=Status.PUBLISHED,
		blank=True,
	)
	is_demo = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ("-created_at", "-pk")
		constraints = [
			models.CheckConstraint(
				condition=Q(area_sqm__gt=0),
				name="property_area_must_be_positive",
			),
			models.CheckConstraint(
				condition=Q(monthly_rent__gt=0),
				name="property_rent_must_be_positive",
			),
		]

	def __str__(self):
		return f"{self.title} — {self.city}"


class Favorite(models.Model):
	user = models.ForeignKey("users.User", on_delete=models.CASCADE, related_name="favorites")
	property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="favorites")
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		constraints = [
			models.UniqueConstraint(fields=("user", "property"), name="unique_user_property_favorite"),
		]
		ordering = ("-created_at",)


class Conversation(models.Model):
	property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="conversations")
	client = models.ForeignKey(
		"users.User",
		on_delete=models.CASCADE,
		related_name="client_conversations",
	)
	landlord = models.ForeignKey(
		"users.User",
		on_delete=models.CASCADE,
		related_name="landlord_conversations",
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ("-updated_at",)
		constraints = [
			models.UniqueConstraint(
				fields=("property", "client"),
				name="unique_property_client_conversation",
			),
		]

	def __str__(self):
		return f"{self.property.title}: {self.client} and {self.landlord}"


class ConversationMessage(models.Model):
	conversation = models.ForeignKey(
		Conversation,
		on_delete=models.CASCADE,
		related_name="messages",
	)
	sender = models.ForeignKey(
		"users.User",
		on_delete=models.CASCADE,
		related_name="sent_conversation_messages",
	)
	body = models.TextField(max_length=4000)
	is_read = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ("created_at", "pk")

	def __str__(self):
		return f"Message from {self.sender} in conversation {self.conversation_id}"
