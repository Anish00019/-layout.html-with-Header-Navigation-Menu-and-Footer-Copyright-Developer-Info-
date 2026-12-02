from django.urls import include, path
from layout_app import views

urlpatterns = [
    path("", include("layout_app.urls")),
    path("about/", views.base_layout_demo),
    path("contact/", views.base_layout_demo),
]
