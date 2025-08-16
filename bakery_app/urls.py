from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("cakes/", views.cakes, name="cakes"),
    
    # Cakes page - works for /cakes/ and /cakes.html
    path('cakes.html', views.cakes),
    path('sweets.html', views.sweets),
    path('cookie.html', views.cookie),

    path("sweets/", views.sweets, name="sweets"),
    path("cookie/", views.cookie, name="cookie"),
    path("detail/", views.detail, name="detail"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path('payment/', views.payment, name='payment'),
    path('order/', views.order, name='order'),
     
]
