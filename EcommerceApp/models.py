from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator


class customUserModel(AbstractUser):
    USER_TYPES = [
        ('Admin', 'Admin'),
        ('Customer', 'Customer'),
    ]

    user_type = models.CharField(null=True, max_length=100, choices=USER_TYPES)

    def __str__(self):
        return f'{self.username}'


class customerProfileModel(models.Model):
    user = models.OneToOneField(
        customUserModel,
        on_delete=models.CASCADE,
    )
    name = models.CharField(max_length=50,null=True)
    address = models.CharField(max_length=50,null=True)
    phone = models.CharField(max_length=50,null=True)

    def __str__(self):
        return f'{self.name}'


class adminProfileModel(models.Model):
    user = models.OneToOneField(
        customUserModel,
        on_delete=models.CASCADE,
    )
    name = models.CharField(max_length=50,null=True)
    store_name = models.CharField(max_length=50,null=True)
    phone = models.CharField(max_length=50,null=True)
    store_address = models.CharField(max_length=50,null=True)

    def __str__(self):
        return f'{self.name}'


class categoryModel(models.Model):
    user = models.ForeignKey(
        adminProfileModel,
        on_delete=models.CASCADE
    )
    category_name = models.CharField(null=True, max_length=50)
    description = models.TextField(null=True)

    def __str__(self):
        return f'{self.category_name}'


class productManagementModel(models.Model):
    user = models.ForeignKey(
        adminProfileModel,
        on_delete=models.CASCADE
    )
    category = models.ForeignKey(
        categoryModel,
        on_delete=models.CASCADE
    )
    product_name = models.CharField(null=True, max_length=50)
    price = models.FloatField(null=True)
    stock = models.FloatField(null=True)
    description = models.TextField(null=True)
    product_image = models.ImageField(upload_to='admin/product/image', null=True)

    def __str__(self):
        return f'{self.product_name}'


class productOrderModel(models.Model):

    PAYMENT_METHOD =[
        ('COD', 'COD'),
        ('Online', 'Online'),
    ]
    ORDER_STATUS =[
        ('Pending', 'Pending'),
        ('In-Progress', 'In-Progress'),
        ('Shipped', 'Shipped'),
        ('Deliverd', 'Deliverd'),
        ('Cancelled', 'Cancelled'),
    ]
    PAYMENT_STATUS =[
        ('Paid', 'Paid'),
        ('Unpaid', 'Unpaid'),
    ]

    product = models.ForeignKey(
        productManagementModel,
        on_delete=models.CASCADE,
    )
    customer = models.ForeignKey(
        customerProfileModel,
        on_delete=models.CASCADE,
    )

    quantity = models.PositiveIntegerField(null=True)
    payment_method = models.CharField(choices=PAYMENT_METHOD, max_length=50,null=True)
    payment_status = models.CharField(choices=PAYMENT_STATUS, max_length=50,null=True,default='Unpaid')
    order_status = models.CharField(choices=ORDER_STATUS, max_length=50,null=True,default='Pending')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.product}'

class reviewModel(models.Model):
    product = models.ForeignKey(
        productManagementModel,
        on_delete=models.CASCADE,
    )
    customer = models.ForeignKey(
        customerProfileModel,
        on_delete=models.CASCADE,
    )

    review = models.TextField(null=True)
    rating = models.PositiveIntegerField(
        null=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10),
        ]
    )


    def __str__(self):
        return f'{self.rating}'

