# 🍔 FoodApp - Premium Food Delivery Platform

A sleek, high-performance, and visually stunning Food Delivery application built with **Django** and **Bootstrap 5**. This platform offers a seamless user experience for exploring restaurants, customizing meals, and managing a real-time shopping cart.

---

## ✨ Key Features

### 🏪 Restaurant Discovery
- **Smart Filtering**: Categorize restaurants by *Veg*, *Non-Veg*, or *Mixed* diets.
- **Dynamic Sorting**: Order restaurants by **Rating** (high to low) or **Distance** (nearest first).
- **Premium UI**: Each restaurant features high-resolution imagery and clear metadata (distance, category, price-for-one).

### 🍕 Interactive Menu & Customization
- **Elegant Menu Layout**: Redesigned Flexbox-based layout that prevents UI overlapping and ensures visual clarity.
- **Customization Modal**: Add extra toppings or select sizes (e.g., *Extra Cheese*, *Large Size*) with a real-time price calculator.
- **Veg/Non-Veg Indicators**: Clearly marked items for dietary preferences.

### 🛒 Advanced AJAX Cart System
- **Session-Based Storage**: No login required to start building your order. Carts are persisted via Django Sessions.
- **Real-Time Updates**:
    - Add items and see the "+ ADD" button transform into a quantity controller instantly.
    - Global cart badge in the navbar updates with a bounce animation.
    - Cart summary (Subtotal, Tax, Delivery) updates dynamically via AJAX.
- **Clean Cart Management**: View, increase, decrease, or remove items with a single click.

---

## 🛠️ Technology Stack

- **Backend**: [Django 5.x](https://www.djangoproject.com/)
- **Frontend**: 
    - [Bootstrap 5](https://getbootstrap.com/) for grid and components.
    - [JQuery](https://jquery.com/) for non-blocking AJAX interactions.
    - Vanilla CSS for custom animations and themed variables.
- **Database**: SQLite (Development)
- **Design**: Premium Red Theme (`#ff4d4d`), Poppins Typography, and Soft Glassmorphism effects.

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python installed. You can install Django via pip:
```bash
pip install django
```

### 2. Setup the Database
Clone the repository and run migrations:
```bash
python manage.py migrate
```

### 3. Load Sample Data
The project comes with a pre-configured `dummy_data.json` containing restaurants and food items:
```bash
python manage.py loaddata dummy_data.json
```

### 4. Run the Application
Start the development server:
```bash
python manage.py runserver
```
Visit `http://localhost:8000` to start exploring!

---

## 📁 Project Structure

```text
FoodApp/
├── foodapp/            # Project configuration & settings
├── restaurant/         # Core app logic (models, views, urls)
│   ├── fixtures/       # Initial data (dummy_data.json)
│   └── models.py       # Restaurant & FoodItem definitions
├── static/             # Assets (CSS, JS, Images)
│   ├── css/style.css   # Main theme & animations
│   └── js/cart.js      # AJAX Cart logic
├── templates/          # HTML Templates
│   ├── base.html       # Shared layout & navbar
│   └── restaurant/     # Page-specific templates (home, detail, cart)
└── media/              # Dynamic restaurant and food images
```

---

## 👨‍💻 Development Features
- **CSRF Protected AJAX**: Secure POST requests for all cart operations.
- **Custom Helper Functions**: Centralized logic for cart count and total calculation in `views.py`.
- **Responsive Flexbox Design**: Optimized for mobile, tablet, and desktop views.

---
*Created with ❤️ for food lovers.*
