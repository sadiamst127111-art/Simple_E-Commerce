from EcommerceApp.views import *
from django.urls import path


urlpatterns = [
    path('', login_view, name='login_view'),
    path('register/', register_view, name='register_view'),
    path('logout/', logout_view, name='logout_view'),

    path('dashboard/', dashboard, name='dashboard'),

    path('profile/', profile_view, name='profile_view'),
    path('profile-update/', profile_update, name='profile_update'),

    path('add-category/', add_category, name='add_category'),

    path('add-product/', add_product, name='add_product'),

    path('all-orders/', all_orders, name='all_orders'),

    path('my-orders/', my_orders, name='my_orders'),
    path('add-order/<str:p_id>/', add_order, name='add_order'),
    path('update-order/<str:o_id>/', update_order, name='update_order'),

    path('add-review/<str:p_id>/', add_review, name='add_review'),

    path('see-review/<str:p_id>/', see_review, name='see_review'),
]