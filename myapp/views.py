from django.shortcuts import redirect, render, get_object_or_404
from .models import Product, Collection, Customer, Order, Cart, CartItem, LikedItems


def home(request):
    products = Product.objects.select_related('collection').prefetch_related('promotions').all()

    return render(request, 'myapp/home.html', {
        'products': products
    })


# def product_detail(request, product_id):
#     product = get_object_or_404(
#         Product.objects.select_related('collection').prefetch_related('promotions'),
#         pk=product_id
#     )

#     return render(request, 'myapp/product_detail.html', {
#         'product': product
#     })



def product_detail(request, id):
    product = get_object_or_404(Product, pk=id)

    if request.method == "POST" and request.FILES.get('image'):
        product.image = request.FILES['image']
        product.save()
        return redirect('product_detail', pk=product.id)
    
    return render(request, 'myapp/product_detail.html', {'product': product})
    #return render(request, 'product_details.html', {'product': product})



def collections_view(request):
    collections = Collection.objects.prefetch_related('product_set').all()

    return render(request, 'myapp/collections.html', {
        'collections': collections
    })


def customer_orders(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)

    orders = Order.objects.filter(customer=customer).prefetch_related('orderitem_set')

    return render(request, 'myapp/customer_orders.html', {
        'customer': customer,
        'orders': orders
    })


def cart_view(request, cart_id):
    cart = get_object_or_404(Cart, pk=cart_id)

    items = CartItem.objects.filter(cart=cart).select_related('product')

    return render(request, 'myapp/cart.html', {
        'cart': cart,
        'items': items
    })


def liked_items_view(request, user_id):
    liked_items = LikedItems.objects.filter(user_id=user_id)

    return render(request, 'myapp/liked_items.html', {
        'liked_items': liked_items
    })