# ShopSite (Django) — Roles: Customer, Partner, Delivery Boy

## Quick Start
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

python manage.py runserver 0.0.0.0:8000
```

## How to Use
- Go to /admin and create Categories and Products. Set `partner` for each product.
- Users can register and choose role (Customer, Partner, Delivery Boy).
- Customers add products to cart, go to Checkout (COD), and place order.
- Partners open **Dashboard → Partner Dashboard** to see related orders and assign a Delivery Boy.
- Delivery Boys open **Dashboard → Delivery Dashboard** to see assignments and mark delivered.
