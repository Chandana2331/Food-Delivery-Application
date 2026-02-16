from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Restaurant, FoodItem

def get_cart_count(request):
    cart = request.session.get('cart', {})
    total_count = 0
    for item in cart.values():
        if isinstance(item, dict):
            total_count += item.get('quantity', 0)
        else:
            total_count += item
    return total_count

def calculate_cart_totals(request):
    cart = request.session.get('cart', {})
    subtotal = 0
    
    # Pre-define option prices as per user requirement 7 in previous task
    option_prices = {
        "Extra Cheese": 20,
        "Extra Sauce": 10,
        "Large Size": 40
    }
    
    for item_id, item_data in cart.items():
        food = FoodItem.objects.filter(id=item_id).first()
        if food:
            base_price = food.price
            for opt in item_data.get('options', []):
                base_price += option_prices.get(opt, 0)
            
            item_subtotal = base_price * item_data.get('quantity', 0)
            subtotal += item_subtotal
            
    delivery_fee = 40 if subtotal > 0 else 0
    tax = round(subtotal * 0.05, 2) # 5% tax
    grand_total = subtotal + delivery_fee + tax
    
    return {
        'subtotal': subtotal,
        'delivery_fee': delivery_fee,
        'tax': tax,
        'grand_total': grand_total
    }

def home(request):
    category_filter = request.GET.get('category', 'All')
    sort_by = request.GET.get('sort', 'rating')
    restaurants = Restaurant.objects.all()
    if category_filter != 'All':
        restaurants = restaurants.filter(category=category_filter)
    if sort_by == 'rating':
        restaurants = restaurants.order_by('-rating')
    elif sort_by == 'distance':
        restaurants = restaurants.order_by('distance')
    cart_count = get_cart_count(request)
    context = {
        'restaurants': restaurants,
        'category_filter': category_filter,
        'sort_by': sort_by,
        'cart_count': cart_count,
    }
    return render(request, 'restaurant/home.html', context)

def restaurant_detail(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    food_items = restaurant.food_items.all()
    cart = request.session.get('cart', {})
    for item in food_items:
        item_data = cart.get(str(item.id), {})
        if isinstance(item_data, dict):
            item.cart_quantity = item_data.get('quantity', 0)
        else:
            item.cart_quantity = item_data
    cart_count = get_cart_count(request)
    context = {
        'restaurant': restaurant,
        'food_items': food_items,
        'cart_count': cart_count,
    }
    return render(request, 'restaurant/detail.html', context)

def add_to_cart(request):
    if request.method == 'POST':
        item_id = str(request.POST.get('item_id'))
        options = request.POST.getlist('options[]')
        cart = request.session.get('cart', {})
        if item_id in cart:
            if isinstance(cart[item_id], dict):
                cart[item_id]['quantity'] += 1
                if options:
                    cart[item_id]['options'] = options
            else:
                cart[item_id] = {'quantity': cart[item_id] + 1, 'options': options if options else []}
        else:
            cart[item_id] = {
                'quantity': 1,
                'options': options if options else []
            }
        request.session['cart'] = cart
        request.session.modified = True
        return JsonResponse({
            'status': 'success',
            'quantity': cart[item_id]['quantity'],
            'cart_count': get_cart_count(request)
        })
    return JsonResponse({'status': 'error'}, status=400)

def update_cart(request):
    if request.method == 'POST':
        item_id = str(request.POST.get('item_id'))
        action = request.POST.get('action')
        cart = request.session.get('cart', {})
        if item_id in cart:
            if not isinstance(cart[item_id], dict):
                cart[item_id] = {'quantity': cart[item_id], 'options': []}
            if action == 'increase':
                cart[item_id]['quantity'] += 1
            elif action == 'decrease':
                cart[item_id]['quantity'] -= 1
                if cart[item_id]['quantity'] <= 0:
                    del cart[item_id]
                    request.session['cart'] = cart
                    request.session.modified = True
                    totals = calculate_cart_totals(request)
                    return JsonResponse({
                        'status': 'success',
                        'quantity': 0,
                        'cart_count': get_cart_count(request),
                        **totals
                    })
            request.session['cart'] = cart
            request.session.modified = True
            
            totals = calculate_cart_totals(request)
            return JsonResponse({
                'status': 'success',
                'quantity': cart[item_id]['quantity'],
                'cart_count': get_cart_count(request),
                **totals
            })
    return JsonResponse({'status': 'error'}, status=400)

def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    option_prices = {"Extra Cheese": 20, "Extra Sauce": 10, "Large Size": 40}
    
    for item_id, item_data in cart.items():
        food = FoodItem.objects.filter(id=item_id).first()
        if food:
            base_price = food.price
            for opt in item_data.get('options', []):
                base_price += option_prices.get(opt, 0)
            
            cart_items.append({
                'food': food,
                'quantity': item_data.get('quantity', 0),
                'options': item_data.get('options', []),
                'price': base_price,
            })
            
    totals = calculate_cart_totals(request)
    cart_count = get_cart_count(request)
    
    context = {
        'cart_items': cart_items,
        'cart_count': cart_count,
        **totals
    }
    return render(request, 'restaurant/cart.html', context)

def remove_from_cart(request):
    if request.method == 'POST':
        item_id = str(request.POST.get('item_id'))
        cart = request.session.get('cart', {})
        if item_id in cart:
            del cart[item_id]
            request.session['cart'] = cart
            request.session.modified = True
            totals = calculate_cart_totals(request)
            return JsonResponse({
                'status': 'success',
                'cart_count': get_cart_count(request),
                **totals
            })
    return JsonResponse({'status': 'error'}, status=400)
