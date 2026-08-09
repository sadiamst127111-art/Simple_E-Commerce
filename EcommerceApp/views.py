from django.shortcuts import render, redirect
from EcommerceApp.models import *
from EcommerceApp.forms import *
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout


def register_view(request):

    form_data = userForm()

    if request.method == 'POST':
        form_data = userForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('login_view')

    context = {
        'form_data' : form_data
    }

    return render(request, 'register.html', context)

def login_view(request):

    form_data = AuthenticationForm()

    if request.method == 'POST':
        form_data = AuthenticationForm(request, data=request.POST)
        if form_data.is_valid():
            user = form_data.get_user()
            login(request, user)
            return redirect('dashboard')

    context = {
        'form_data' : form_data
    }
    return render(request, 'login.html', context)


@login_required
def logout_view(request):

    logout(request)
    return redirect('login_view')


@login_required
def dashboard(request):

    product_data = productManagementModel.objects.all()

    context = {
        'product_data' : product_data
    }

    return render(request, 'dashboard.html', context)


@login_required
def profile_view(request):

    if request.user.user_type == 'Admin':
        try:
            user_data = adminProfileModel.objects.get(user=request.user)
        except:
            user_data = adminProfileModel.objects.create(user=request.user)

        context = {
            'user_data' : user_data,
        }

        return render(request, 'profile_view.html', context)

    if request.user.user_type == 'Customer':
        try:
            user_data = customerProfileModel.objects.get(user=request.user)
        except:
            user_data = customerProfileModel.objects.create(user=request.user)

        context = {
            'user_data' : user_data,
        }

        return render(request, 'profile_view.html', context)


@login_required
def profile_update(request):

    if request.user.user_type == 'Admin':
        try:
            user_data = adminProfileModel.objects.get(user=request.user)
        except:
            user_data = adminProfileModel.objects.create(user=request.user)

        form_data = adminProfileForm(instance=user_data)

        if request.method == 'POST':
            form_data = adminProfileForm(request.POST, instance=user_data)
            if form_data.is_valid():
                form_data.save()
                return redirect('profile_view')

        context = {
            'form_data' : form_data,
        }

        return render(request, 'profile_update.html', context)

    if request.user.user_type == 'Customer':
        try:
            user_data = customerProfileModel.objects.get(user=request.user)
        except:
            user_data = customerProfileModel.objects.create(user=request.user)

        form_data = customerProfileForm(instance=user_data)

        if request.method == 'POST':
            form_data = customerProfileForm(request.POST, instance=user_data)
            if form_data.is_valid():
                form_data.save()
                return redirect('profile_view')

        context = {
            'form_data' : form_data,
        }

        return render(request, 'profile_update.html', context)


@login_required
def add_category(request):
    if request.user.user_type == 'Admin':
        try:
            user_data = adminProfileModel.objects.get(user=request.user)
        except adminProfileModel.DoesNotExist:
            return redirect('profile_update')

        form_data = categoryForm()

        if request.method == 'POST':
            form_data = categoryForm(request.POST)
            if form_data.is_valid():
                data = form_data.save(commit=False)
                data.user = user_data
                data.save()
                return redirect('dashboard')

        context = {
            'form_data' : form_data,
        }

        return render(request, 'add_category.html', context)


@login_required
def add_product(request):
    if request.user.user_type == 'Admin':
        try:
            user_data = adminProfileModel.objects.get(user=request.user)
        except adminProfileModel.DoesNotExist:
            return redirect('profile_update')

        form_data = productManagementForm()

        if request.method == 'POST':
            form_data = productManagementForm(request.POST, request.FILES)
            if form_data.is_valid():
                data = form_data.save(commit=False)
                data.user = user_data
                data.save()
                return redirect('dashboard')

        context = {
            'form_data' : form_data,
        }

        return render(request, 'add_product.html', context)


@login_required
def add_order(request, p_id):
    if request.user.user_type == 'Customer':
        try:
            customer = customerProfileModel.objects.get(user=request.user)
        except customerProfileModel.DoesNotExist:
            return redirect('profile_update')

        product = productManagementModel.objects.get(id=p_id)

        form_data = productOrderForm()

        if request.method == 'POST':
            form_data = productOrderForm(request.POST, request.FILES)
            if form_data.is_valid():
                data = form_data.save(commit=False)
                data.customer = customer
                data.product = product
                data.save()
                return redirect('my_orders')

        context = {
            'form_data' : form_data,
        }

        return render(request, 'add_order.html', context)


@login_required
def my_orders(request):

    if request.user.user_type == 'Customer':

        customer = customerProfileModel.objects.get(user=request.user)

        orders = productOrderModel.objects.filter(customer=customer)

        context = {
            'orders' : orders,
        }

        return render(request, 'my_orders.html', context)


@login_required
def all_orders(request):

    if request.user.user_type == 'Admin':

        seller = adminProfileModel.objects.get(user=request.user)

        orders = productOrderModel.objects.filter(product__user=seller)

        context = {
            'orders' : orders,
        }

        return render(request, 'all_orders.html', context)


@login_required
def update_order(request, o_id):
    if request.user.user_type == 'Admin':

        order_data = productOrderModel.objects.get(id=o_id)

        form_data = oderUpdateForm(instance=order_data)

        if request.method == 'POST':
            form_data = oderUpdateForm(request.POST, instance=order_data)
            if form_data.is_valid():
                form_data.save()
                return redirect('all_orders')

        context = {
            'form_data' : form_data,
        }
        return render(request, 'update_order.html', context)


@login_required
def add_review(request, p_id):
    if request.user.user_type == 'Customer':
        product = productManagementModel.objects.get(id=p_id)
        customer = customerProfileModel.objects.get(user=request.user)

        form_data = reviewForm()

        if request.method == 'POST':
            form_data = reviewForm(request.POST)
            if form_data.is_valid():
                data = form_data.save(commit=False)
                data.product = product
                data.customer = customer
                data.save()
                return redirect('my_orders')

        context = {
            'form_data' : form_data,
        }

        return render(request, 'add_review.html', context)

@login_required
def see_review(request, p_id):

    product_data = productManagementModel.objects.get(id=p_id)

    review_data = reviewModel.objects.filter(product=product_data)

    context = {
        'review_data' : review_data,
    }

    return render(request, 'see_review.html', context)












