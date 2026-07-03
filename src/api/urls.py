from django.urls import include, path

urlpatterns = [
    path("users/", include("src.apps.users.urls")),
    path("catalog/", include("src.apps.catalog.urls")),
    path("cart/", include("src.apps.cart.urls")),
    path("orders/", include("src.apps.orders.urls")),
]
