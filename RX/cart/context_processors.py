from .models import Cart, CartItem
from .views import _cart_id

def cart_counter(request):
    """
    Returns total quantity of items in cart for navbar
    Works for both authenticated users and guests
    """
    counter = 0
    try:
        if request.user.is_authenticated:
            cart_items = CartItem.objects.filter(user=request.user, active=True)
        else:
            
            cart = Cart.objects.filter(cart_id=_cart_id(request)).first()
            if cart:
                cart_items = CartItem.objects.filter(cart=cart, active=True)
            else:
                cart_items = []
        for item in cart_items:
            counter += item.quantity
    except:
        counter = 0
    return {'cart_count': counter}
