from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Product, UserProfile, Order, OrderItem
from .forms import ProductForm

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('product_list')
        else:
            messages.error(request, 'Неверный логин или пароль')
    return render(request, 'store/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def product_list(request):
    products = Product.objects.all()
    role = 'guest'
    if request.user.is_authenticated:
        user_profile = UserProfile.objects.filter(user=request.user).first()
        role = user_profile.role if user_profile else 'client'

    # Filtering and sorting for manager and admin
    if role in ['manager', 'admin']:
        sort_by = request.GET.get('sort', 'name')
        if sort_by == 'quantity':
            products = products.order_by('quantity')
        else:
            products = products.order_by('name')

        supplier_filter = request.GET.get('supplier')
        if supplier_filter:
            products = products.filter(supplier__name=supplier_filter)

        search_query = request.GET.get('search')
        if search_query:
            products = products.filter(
                Q(name__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(category__name__icontains=search_query) |
                Q(manufacturer__name__icontains=search_query) |
                Q(supplier__name__icontains=search_query)
            )

    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'role': role,
        'suppliers': Product.objects.values_list('supplier__name', flat=True).distinct() if role in ['manager', 'admin'] else [],
    }
    return render(request, 'store/product_list.html', context)

@login_required
def product_create(request):
    user_profile = UserProfile.objects.filter(user=request.user).first()
    if user_profile and user_profile.role != 'admin':
        messages.error(request, 'У вас нет прав для добавления товаров')
        return redirect('product_list')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Товар добавлен')
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'store/product_form.html', {'form': form, 'title': 'Добавить товар'})

@login_required
def product_update(request, pk):
    user_profile = UserProfile.objects.filter(user=request.user).first()
    if user_profile and user_profile.role != 'admin':
        messages.error(request, 'У вас нет прав для редактирования товаров')
        return redirect('product_list')

    product = Product.objects.get(pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Товар обновлен')
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'store/product_form.html', {'form': form, 'title': 'Редактировать товар'})

@login_required
def product_delete(request, pk):
    user_profile = UserProfile.objects.filter(user=request.user).first()
    if user_profile and user_profile.role != 'admin':
        messages.error(request, 'У вас нет прав для удаления товаров')
        return redirect('product_list')

    product = Product.objects.get(pk=pk)
    # Check if product is in orders
    if OrderItem.objects.filter(product=product).exists():
        messages.error(request, 'Нельзя удалить товар, который присутствует в заказах')
        return redirect('product_list')

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Товар удален')
        return redirect('product_list')
    return render(request, 'store/product_confirm_delete.html', {'product': product})
