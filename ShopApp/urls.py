from django.urls import path
from .views import *

urlpatterns = [
    path('', DashboardPage, name='dashboard'),
    
    path('registration/', RegPAge, name='registration'),
    path('login/', LoginPage, name='login'),
    path('logout/', LogoutPage, name='logout'),
    
    
    
    
    path('addCategory/',CategoryPage , name='addCategory'),
    path('addProduct/',ProductPage , name='addProduct'),
    path('editProduct/<str:id>/',EditProductModel , name='editProduct'),
    path('delProduct/<str:id>/',DeleteProduct , name='deleteProduct'),
    
    
    path('viewproduct/<str:id>/',ViewProduct , name='viewProduct'),
    path('orderlist/',OrderList , name='orderlist'),
    path('delorder/<str:id>/',OrderDelete , name='delorder'),
]