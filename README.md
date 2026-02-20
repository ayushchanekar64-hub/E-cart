# E-Commerce Website - Django Full-Stack Application

A complete e-commerce website built with Django (backend) and HTML/CSS/JavaScript (frontend), featuring user authentication, product management, shopping cart, and order processing.

## Features

### Core Functionality
- **User Authentication**: Registration, login, logout with Django's built-in auth system
- **Product Management**: Product listing, detailed product pages, categories, and search
- **Shopping Cart**: Add/remove items, update quantities, session-based cart
- **Order Processing**: Complete checkout flow, order history, order management
- **Admin Panel**: Django admin for managing products, categories, and orders
- **Responsive Design**: Mobile-friendly interface using Bootstrap 5

### Advanced Features
- **Product Reviews**: User ratings and reviews for products
- **Search Functionality**: Search products by name and description
- **Category Filtering**: Browse products by category
- **Product Images**: Multiple images per product with gallery view
- **Discount System**: Product discounts with percentage display
- **Stock Management**: Track product availability
- **Featured Products**: Highlight special products on homepage

## Project Structure

```
ecommerce-project/
├── manage.py
├── requirements.txt
├── README.md
├── ecommerce/                 # Main project directory
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── store/                     # Products app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── cart/                      # Shopping cart app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── cart.py
│   ├── context_processors.py
│   ├── forms.py
│   ├── urls.py
│   └── views.py
├── orders/                    # Order processing app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── templates/                 # HTML templates
│   ├── base.html
│   ├── registration/
│   │   ├── login.html
│   │   └── signup.html
│   ├── store/
│   │   ├── home.html
│   │   ├── product_list.html
│   │   ├── product_detail.html
│   │   └── category_list.html
│   ├── cart/
│   │   └── detail.html
│   └── orders/
│       ├── create.html
│       ├── detail.html
│       └── history.html
├── static/                    # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
├── media/                     # User uploaded files
│   ├── products/
│   └── categories/
└── db.sqlite3               # SQLite database
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
# If using Git
git clone <repository-url>
cd ecommerce-project

# Or download and extract the ZIP file
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Database Setup
```bash
# Create database tables
python manage.py makemigrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
```

### Step 5: Collect Static Files
```bash
python manage.py collectstatic
```

### Step 6: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Admin Panel Setup

1. Access the admin panel at `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials
3. Create categories and products to populate your store

### Creating Sample Data
1. **Categories**: Go to "Categories" section and add product categories
2. **Products**: Add products with images, prices, and descriptions
3. **Orders**: View and manage customer orders

## Usage Guide

### For Customers
1. **Registration**: Click "Register" to create a new account
2. **Login**: Use your credentials to access your account
3. **Browse Products**: View all products or filter by category
4. **Search**: Use the search bar to find specific products
5. **Product Details**: Click on any product to see detailed information
6. **Add to Cart**: Add products to your shopping cart
7. **Checkout**: Proceed to checkout and place your order
8. **Order History**: View your past orders in your account dashboard

### For Administrators
1. **Product Management**: Add, edit, or remove products
2. **Category Management**: Organize products into categories
3. **Order Management**: View and update order status
4. **Customer Management**: View registered users
5. **Review Management**: Moderate product reviews

## Database Models

### User (Built-in Django)
- Standard Django User model with authentication

### Category
- name: Category name
- slug: URL-friendly slug
- description: Category description
- image: Category image

### Product
- category: Foreign key to Category
- name: Product name
- slug: URL-friendly slug
- description: Product description
- price: Regular price
- discount_price: Discounted price
- image: Main product image
- stock: Available quantity
- available: Product availability status
- featured: Featured product flag

### Order
- user: Customer who placed the order
- shipping information (name, email, address, etc.)
- status: Order status (pending, processing, shipped, delivered, cancelled)
- paid: Payment status
- created: Order creation timestamp

### OrderItem
- order: Foreign key to Order
- product: Product ordered
- price: Price at time of purchase
- quantity: Quantity ordered

### Review
- product: Product being reviewed
- user: Customer writing the review
- rating: Star rating (1-5)
- comment: Review text

## Customization

### Adding New Features
1. Create new Django apps using `python manage.py startapp <app_name>`
2. Add apps to `INSTALLED_APPS` in `settings.py`
3. Define models, views, and templates
4. Update URLs in respective app's `urls.py`

### Styling
- Modify `static/css/style.css` for custom styling
- The project uses Bootstrap 5 for responsive design
- Custom CSS classes are defined for specific components

### Payment Integration
- The checkout system is ready for payment gateway integration
- Add payment processing in the `orders/views.py` order_create view
- Update order status based on payment results

## Deployment

### Production Settings
1. Set `DEBUG = False` in `settings.py`
2. Configure `ALLOWED_HOSTS` with your domain
3. Set up a production database (PostgreSQL recommended)
4. Configure static files serving
5. Set up environment variables for sensitive data

### Hosting Options
- **Heroku**: Easy deployment with PostgreSQL
- **DigitalOcean**: Full control with Django setup
- **AWS Elastic Beanstalk**: Scalable cloud hosting
- **PythonAnywhere**: Simple Python hosting

## Security Considerations
- CSRF protection is enabled
- Password validation is configured
- User input is properly sanitized
- File uploads are restricted to image types
- SQL injection protection through Django ORM

## Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support
For issues and questions:
1. Check the Django documentation
2. Review the code comments
3. Test with the provided sample data

## License
This project is open source and available under the MIT License.

---

**Happy Coding!** 🎉

Built with ❤️ using Django, Bootstrap, and modern web technologies.
