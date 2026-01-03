from django.urls import path
from store import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('plus/<int:product_id>/', views.plus_cart, name='plus_cart'),
    path('minus/<int:product_id>/', views.minus_cart, name='minus_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('remove/<int:product_id>/', views.remove_cart, name='remove_cart'),
]




