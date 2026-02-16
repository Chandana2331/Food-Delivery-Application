from django.contrib import admin
from .models import Restaurant, FoodItem, Cart

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'category', 'price_per_item', 'distance')
    list_filter = ('category',)
    search_fields = ('name',)

@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'price', 'is_veg')
    list_filter = ('is_veg', 'restaurant')
    search_fields = ('name', 'restaurant__name')

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('food_item', 'quantity', 'session_id')
