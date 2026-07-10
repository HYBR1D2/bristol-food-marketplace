# Bristol Regional Food Network Marketplace

## Project Overview

This project implements a digital marketplace for the Bristol Regional Food Network case study. The system connects local food producers with customers and supports producer registration, customer registration, product listing, product browsing, search, shopping cart, checkout, mock payment, order management, producer order fulfilment and weekly settlement reporting.

The system is built using:

- Django
- Django REST Framework
- PostgreSQL
- Docker
- Docker Compose

## Main Features

- Producer registration and profile creation
- Customer registration and profile creation
- Shared login/logout system
- Role-based navigation
- Product listing by producers
- Product categories
- Product search
- Organic product filtering
- Allergen display
- Seasonal availability status
- Food miles display
- Shopping cart
- Cart quantity update and remove
- Single-producer checkout
- Multi-producer checkout
- Mock payment processing
- 5% network commission calculation
- 95% producer payment calculation
- Producer incoming order dashboard
- Producer order status updates
- Customer order history
- Weekly producer settlement generation
- Admin management panel
- Role-based access control

## How to Run the Project

Open Docker Desktop first.

Then open the project folder in VS Code and run:

```bash
docker compose up

```

Open the marketplace:

```text
http://127.0.0.1:8000/
```

Open the admin panel:

```text
http://127.0.0.1:8000/admin/
```

Open the login page:

```text
http://127.0.0.1:8000/accounts/login/
```

## If Starting From a Fresh Database

Run migrations:

```bash
docker compose exec web python manage.py migrate
```

Create admin user:

```bash
docker compose exec web python manage.py createsuperuser
```

## Test Accounts Used

### Customer

```text
Email: robert.johnson@email.com
Password: Customer12345!
```

### Producer 1

```text
Email: jane.smith@bristolvalleyfarm.com
Password: Producer12345!
Business: Bristol Valley Farm
```

### Producer 2

```text
Email: contact@hillsidedairy.com
Password: Producer12345!
Business: Hillside Dairy
```

## Main URLs

```text
Marketplace:
http://127.0.0.1:8000/

Login:
http://127.0.0.1:8000/accounts/login/

Producer registration:
http://127.0.0.1:8000/accounts/producer/register/

Customer registration:
http://127.0.0.1:8000/accounts/customer/register/

Producer products:
http://127.0.0.1:8000/producer/products/

Producer orders:
http://127.0.0.1:8000/producer/orders/

Producer settlements:
http://127.0.0.1:8000/producer/settlements/

Customer cart:
http://127.0.0.1:8000/cart/

Customer order history:
http://127.0.0.1:8000/customer/orders/

Admin:
http://127.0.0.1:8000/admin/
```

## Docker Data Persistence

The PostgreSQL database uses a Docker volume called:

```text
postgres_data
```

To stop safely:

```bash
CTRL + C
```

or:

```bash
docker compose down
```

Do not run:

```bash
docker compose down -v
```

because `-v` deletes the database volume.

## Commission Logic

The system calculates:

```text
Network commission = 5%
Producer payment = 95%
```

Example:

```text
Order subtotal: £7.00
Commission: £0.35
Producer payment: £6.65
```

## Mock Payment

The checkout process uses mock payment only. No real payment provider or real financial transaction is used.

## Security

The system includes role-based access control:

- Customers cannot access producer product pages.
- Customers cannot access producer orders.
- Customers cannot access producer settlements.
- Unauthenticated users are redirected to login before accessing the cart.
- Producers cannot add products to cart using producer accounts.
- Producers only see their own producer sub-orders.
