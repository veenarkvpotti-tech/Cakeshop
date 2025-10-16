
from django.urls import path,include
from.import views

urlpatterns = [
    path('',views.index),
    path('reg_view',views.reg_view,name='reg_view'),
    path('cake_view',views.cake_view,name='cake_view'),
    path('home_view',views.home_view,name='home_view'),
    path('about_view',views.about_view,name='about_view'),
    path('login_view',views.login_view,name='login_view'),
    path('admin_home',views.admin_home,name='admin_home'),
    path('user_home',views.user_home,name='user_home'),
    path('logout_view',views.logout_view,name='logout_view'),
    path('upload',views.upload_prdct,name='upload'),
    path('proct_list_admin',views.proct_list_admin,name='proct_list_admin'),
    path('delete_product/<int:product_id>/',views.delete_product,name='delete_product'),
    path('update_product/<int:product_id>/',views.update_product,name='update_product'),
    path('view_prct',views.view_prct,name='view_prct'),
    path('add_to_cart/<int:product_id>',views.add_to_cart,name='add_to_cart'),
    path('view_cart',views.view_cart,name='view_cart'),
    path('update_quatity/<int:cart_id>/<str:action>',views.update_quantity,name='update_quantity'),
    path('remove_cart_item/<int:cart_id>',views.remove_cart_item,name='remove_cart_item')

    

]