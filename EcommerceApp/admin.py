from django.contrib import admin
from EcommerceApp.models import *

admin.site.register([
    customUserModel,
    customerProfileModel,
    adminProfileModel,
    categoryModel,
    productManagementModel,
    productOrderModel,
    reviewModel
])