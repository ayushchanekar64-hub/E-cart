from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from .forms import OrderCreateForm
from cart.cart import Cart


@login_required
@require_POST
def order_create(request):
    cart = Cart(request)
    if not cart:
        messages.error(request, 'Your cart is empty!')
        return redirect('cart_detail')
    
    form = OrderCreateForm(request.POST)
    if form.is_valid():
        order = form.save(commit=False)
        order.user = request.user
        order.save()
        
        for item in cart:
            OrderItem.objects.create(order=order,
                                     product=item['product'],
                                     price=item['price'],
                                     quantity=item['quantity'])
        
        # clear the cart
        cart.clear()
        
        # launch asynchronous task
        # order_created.delay(order.id)
        
        messages.success(request, 'Order placed successfully!')
        return redirect('order_detail', order_id=order.id)
    
    return render(request, 'orders/create.html', {'cart': cart, 'form': form})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/detail.html', {'order': order})


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'orders/history.html', {'orders': orders})
