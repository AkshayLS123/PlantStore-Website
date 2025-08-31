"""
URL configuration for plantproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from plantshop import views
from django.conf import settings 
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Login,name="login"),
    path('home/',views.Home,name="home"),
    path('signup/',views.SignUP,name="signup"),
    path('logout/',views.logout,name="logout"),
    path('change/',views.change,name="change"),
    path('changesuccess/',views.changed_success,name= 'changesuccess'),
    path('item/<int:pk>',views.Item_detail,name='item'),
    path('add-to-cart/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('order_details/', views.order_details, name='order_details'),
    path('orders/', views.view_orders, name='view_orders'),
    path('remove_from_cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('item_removed/', views.item_removed, name='item_removed') ,
    path('remove_order/<int:item_id>/', views.remove_order, name='remove_order'),
    path('order_removed/', views.order_removed, name='order_removed')
    


]
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
