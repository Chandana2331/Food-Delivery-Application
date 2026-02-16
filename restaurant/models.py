from django.db import models

class Restaurant(models.Model):
    CATEGORY_CHOICES = [
        ('Veg', 'Veg'),
        ('Non-Veg', 'Non-Veg'),
        ('Mixed', 'Mixed'),
    ]
    name = models.CharField(max_length=255)
    rating = models.FloatField(default=0.0)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    price_per_item = models.IntegerField()  # Average price for two or per item as requested
    distance = models.FloatField()  # In km
    image = models.ImageField(upload_to='restaurant_images/', blank=True, null=True)

    def __str__(self):
        return self.name

class FoodItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='food_items')
    name = models.CharField(max_length=255)
    price = models.IntegerField()
    description = models.TextField()
    is_veg = models.BooleanField(default=True)
    image = models.ImageField(upload_to='food_images/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.restaurant.name})"

class Cart(models.Model):
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    session_id = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.food_item.name} x {self.quantity}"
