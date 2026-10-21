from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from shop.models import Product, Order, OrderPosition
from .basket import Basket
from .forms import BasketAddProductForm, OrderForm

def basket_detail(request):
    basket = Basket(request)
    return render(request, 'basket/detail.html', {'basket': basket})

def basket_remove(request, product_id):
    basket = Basket(request)
    product = get_object_or_404(Product, pk=product_id)
    basket.remove(product)
    return redirect('basket:basket_detail')

def basket_clear(request):
    basket = Basket(request)
    basket.clear()
    return redirect('basket:basket_detail')

@require_POST
def basket_add(request, product_id):
    basket = Basket(request)
    product = get_object_or_404(Product, pk=product_id)
    form = BasketAddProductForm(request.POST)
    
    if form.is_valid():
        cd = form.cleaned_data
        basket.add(
            product=product,
            count=cd['count'],
            update_count=cd['reload']
        )
    return redirect(request.META.get('HTTP_REFERER', 'product_list'))

@login_required
def basket_buy(request):
    basket = Basket(request)
    if len(basket) <= 0:
        return redirect('product_list')
    
    form = OrderForm(request.POST)
    if form.is_valid():
        order = Order.objects.create(
            buyer_firstname=form.cleaned_data['buyer_firstname'],
            buyer_name=request.user.username, 
            buyer_surname=form.cleaned_data['buyer_surname'],
            comment=form.cleaned_data['comment'],
            delivery_address=form.cleaned_data['delivery_address'],
            delivery_type=form.cleaned_data['delivery_type']
        )
        
        for item in basket:
            OrderPosition.objects.create(
                order=order,
                product=item['product'],
                count=item['count']
            )
        
        basket.clear()
        return render(request, 'shop/order_success.html')
    
    return redirect('basket:order_open')

@login_required
def open_order(request):
    context = {
        'form_order': OrderForm()
    }
    return render(request, 'order/order_form.html', context)