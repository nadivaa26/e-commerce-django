from .models import Cart, CartItem, Wishlist

def cart_wishlist_counts(request):
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        cart_count = CartItem.objects.filter(cart=cart).count()
        wishlist_count = Wishlist.objects.filter(user=request.user).count()
    else:
        cart_count = 0
        wishlist_count = 0
    return {
        'cart_count': cart_count,
        'wishlist_count': wishlist_count,
    }