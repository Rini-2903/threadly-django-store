# Threadly: Django E-commerce Store

A fashion e-commerce web app built with **Django** and **PostgreSQL**. Customers can browse products, filter by category, search, and open product detail pages. Store owners manage inventory through the Django admin.

>  **Status:** In active development. The product catalog is complete; cart, authentication and checkout are in progress (see Roadmap).

## Features

- Product catalog with category filtering
- Keyword search across product names and descriptions
- Pagination (8 products per page)
- Product detail page with price, description and live stock status
- Image uploads for products
- Admin dashboard for managing categories and products (inline price and stock editing)
- Query optimization with `select_related` to avoid N+1 queries
- Secrets and configuration kept out of the codebase using environment variables

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.13, Django 6.1 |
| Database | PostgreSQL 17 |
| Image handling | Pillow |
| Config | python-dotenv |
| Frontend | Django templates, HTML, CSS |

## Screenshots

| Shop page | Product detail |
|---|---|
| ![Shop page](screenshots/shop.png) | ![Product detail](screenshots/detail.png) |

## Data Model

- **Category**: name, slug
- **Product**: category (foreign key), name, slug, description, price, stock, image, is_active, created_at

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Git

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/Rini-2903/threadly-django-store.git
cd threadly-django-store

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt
```

### Create the database

```sql
CREATE DATABASE threadly_db;
```

### Configure environment variables

Copy `.env.example` to `.env` and fill in your values:

```
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=threadly_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

### Run the project

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Shop: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/ (add categories first, then products)

## Project Structure

```
threadly/
├── config/            # Project settings and root URLs
├── store/
│   ├── models.py      # Category and Product models
│   ├── views.py       # Product list and detail views
│   ├── urls.py        # App routes
│   ├── admin.py       # Admin configuration
│   └── templates/store/
├── manage.py
└── requirements.txt
```

## Roadmap

- [x] Product catalog, categories, search, pagination
- [x] Product detail page
- [ ] Session-based shopping cart
- [ ] User signup, login and logout
- [ ] Checkout with order and order-item models (stock deducted in a transaction)
- [ ] Order history
- [ ] Payment integration (Razorpay test mode)
- [ ] REST API with Django REST Framework
- [ ] Automated tests and CI with GitHub Actions
- [ ] Docker setup and live deployment

## Author

**Rinita Sen**: [GitHub](https://github.com/Rini-2903)