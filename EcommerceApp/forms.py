from EcommerceApp.models import *
from django.contrib.auth.forms import UserCreationForm
from django import forms


class userForm(UserCreationForm):
    class Meta:
        model = customUserModel
        fields = ['username', 'user_type', 'email', 'password1', 'password2']


class customerProfileForm(forms.ModelForm):
    class Meta:
        model = customerProfileModel
        fields = '__all__'
        exclude = ['user']

class adminProfileForm(forms.ModelForm):
    class Meta:
        model = adminProfileModel
        fields = '__all__'
        exclude = ['user']

class categoryForm(forms.ModelForm):
    class Meta:
        model = categoryModel
        fields = '__all__'
        exclude = ['user']

class productManagementForm(forms.ModelForm):
    class Meta:
        model = productManagementModel
        fields = '__all__'
        exclude = ['user']

class productOrderForm(forms.ModelForm):
    class Meta:
        model = productOrderModel
        fields = '__all__'
        exclude = ['product','customer','payment_status','order_status']


class oderUpdateForm(forms.ModelForm):
    class Meta:
        model = productOrderModel
        fields = '__all__'
        exclude = ['product','customer','quantity','payment_method']

class reviewForm(forms.ModelForm):
    class Meta:
        model = reviewModel
        fields = '__all__'
        exclude = ['product','customer']
