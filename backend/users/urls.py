from django.urls import path

from . import views


app_name = "site"

urlpatterns = [
    path("", views.home, name="home"),
    path("explore/", views.explore, name="explore"),
    path("property/<int:pk>/", views.property_detail, name="property-detail"),
    path("property/<int:pk>/message/", views.start_conversation, name="start-conversation"),
    path("property/<int:pk>/favorite/", views.toggle_favorite, name="toggle-favorite"),
    path("favorites/", views.favorites, name="favorites"),
    path("messages/", views.inbox, name="inbox"),
    path("messages/<int:pk>/", views.conversation_detail, name="conversation-detail"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("login/", views.sign_in, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.sign_out, name="logout"),
    path("add-property/", views.add_property, name="add-property"),
    path("my-properties/", views.landlord_dashboard, name="landlord-dashboard"),
    path("my-properties/<int:pk>/edit/", views.edit_property, name="edit-property"),
    path("my-properties/<int:pk>/unpublish/", views.unpublish_property, name="unpublish-property"),
    path("my-properties/<int:pk>/delete/", views.delete_property, name="delete-property"),
]
