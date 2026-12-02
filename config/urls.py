from django.urls import include, path

urlpatterns = [
    path("", include("layout_app.urls")),
]
