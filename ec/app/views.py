


# views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from .models import Product, Customer, CartItem, Cart, Order, Wishlist
from .forms import CustomerRegistrasionForm, CustomerProfileForm
from . forms import LoginForm
from django.contrib.auth import authenticate, login, logout



def home(request):
    products = Product.objects.all()
    return render(request, "app/home.html", {'products': products})

def about(request):
    return render(request, "app/about.html")

def contact(request):
    return render(request, "app/contact.html")

def product(request):  # <-- Kedua (versi lebih lengkap)
    products = Product.objects.all()
    return render(request, 'app/product.html', {'products': products})


class CategoryView(View):
    def get(self, request, val):
        products = Product.objects.filter(category=val)
        titles = products.values('id', 'title')
        return render(request, "app/category.html", {
            'product': products,
            'title': titles,
        })

class CategoryTitle(View):
    def get(self, request, pk):
        product_obj = get_object_or_404(Product, pk=pk)
        category_val = product_obj.category
        products = Product.objects.filter(category=category_val)
        titles = products.values('id', 'title')
        return render(request, "app/category.html", {
            'product': products,
            'title': titles,
        })
    
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "app/productdetail.html", {'product': product})


class ProductDetail(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        return render(request, "app/productdetail.html", {
            'product': product,
        })

class CustomerRegistrasionView(View):
    def get(self, request):
        form = CustomerRegistrasionForm()
        return render(request, 'app/customerregistrasion.html', {'form': form})

    def post(self, request):
        form = CustomerRegistrasionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Congratulations! User Registered Successfully!")
            return redirect('login')
        else:
            messages.warning(request, "Invalid input data")
        return render(request, 'app/customerregistrasion.html', {'form': form})
    

@login_required
def profile_view(request):
    try:
        customer = Customer.objects.get(user=request.user)
    except Customer.DoesNotExist:
        customer = None

    return render(request, 'app/profile.html', {'customer': customer})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            form.add_error(None, 'Username atau password salah')

    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def home_view(request):
    return render(request, 'accounts/home.html')

def Address(request):
    add = Customer.objects.filter(user=request.user)
    return render(request, 'app/address.html', {'add': add})




@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
    cart_item.save()
    return redirect('cart')

@login_required
def cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)
    total = sum(item.get_total_price() for item in items)
    return render(request, 'app/cart.html', {'items': items, 'total': total})

@login_required
def remove_from_cart(request, product_id):
    cart = get_object_or_404(Cart, user=request.user)
    item = get_object_or_404(CartItem, cart=cart, product_id=product_id)
    item.delete()
    return redirect('product')

@login_required
def checkout(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)
    if not items:
        messages.warning(request, "Keranjang kosong!")
        return redirect('orders')
    total = sum(item.get_total_price() for item in items)
    if request.method == 'POST':
        address = request.POST.get('address', '')
        order = Order.objects.create(user=request.user, address=address, total_amount=total, is_paid=True)
        order.items.set(items)
        order.calculate_total()
        cart.items.all().delete()  # Clear cart items after order
        messages.success(request, "Checkout berhasil!")
        return redirect('home')

    return render(request, 'app/checkout.html', {'items': items, 'total': total})
def checkout_from_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    total = product.discounted_price  # Atau sesuai logika harga total

    if request.method == "POST":
        address = request.POST.get("address", "")
        order = Order.objects.create(
            user=request.user,
            address=address,
            total_amount=total,
            is_paid=True
        )
        # Kalau Order kamu pakai relasi ke product/item, tambahkan di sini
        messages.success(request, "Checkout langsung dari produk berhasil!")
        return redirect('home')

    return render(request, 'app/checkout.html', {
        'single_product': product,
        'total': total
    })
@login_required
def profile_edit(request):
    customer, created = Customer.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        customer.name = request.POST.get('name')
        customer.locality = request.POST.get('locality')
        customer.city = request.POST.get('city')
        customer.state = request.POST.get('state')
        customer.save()
        return redirect('profile')  # Ganti dengan nama URL untuk tampilan profil

    return render(request, 'app/profile_edit.html', {'customer': customer})

def profile_detail(request):
    customer = get_object_or_404(Customer, user=request.user)
    return render(request, 'app/profiledetail.html', {'customer': customer})

@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Wishlist.objects.get_or_create(user=request.user, product=product)
    return redirect('wishlist')

# View untuk menampilkan isi wishlist
@login_required
def view_wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user)
    all_products = Product.objects.all()  # biar bisa pakai di bagian else template
    return render(request, 'app/wishlist.html', {
        'items': wishlist_items,       # supaya cocok dengan template
        'all_products': all_products,  # biar produk bisa ditampilkan di bagian wishlist kosong
    })

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'app/orders.html', {'orders': orders})

