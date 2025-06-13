from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_view
from .forms import LoginForm
from .views import profile_view

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('product/', views.product, name='product'),

    # Category & Product detail
    path('category/<slug:val>/', views.CategoryView.as_view(), name='category'),
    path('category-title/<int:pk>/', views.CategoryTitle.as_view(), name='category-title'),
    path('productdetail/<int:pk>/', views.ProductDetail.as_view(), name='productdetail'),

    # User profile & address
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('profile/detail/', views.profile_detail, name='profiledetail'),
    path('registrasion/', views.CustomerRegistrasionView.as_view(), name='customerregistrasion'),
    path('address/', views.Address, name='address'),
  

    # Cart & Checkout
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/',            views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_list, name='orders'),
    path('checkout-now/<int:product_id>/', views.checkout_from_product, name='checkout_now'),
    # Wishlist
   path('wishlist/', views.view_wishlist, name='wishlist'),
   path('add_wishlist/<int:product_id>/', views.add_to_wishlist, name='add_wishlist'),


    # Authentication
    path('accounts/login/',
         auth_view.LoginView.as_view(
             template_name='app/login.html',
             authentication_form=LoginForm
         ),
         name='login'
    ),
    path('logout/',
         auth_view.LogoutView.as_view(next_page='login'),
         name='logout'
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
