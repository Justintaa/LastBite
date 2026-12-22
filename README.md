# LastBite - Food Marketplace Web Application

[![CI](https://github.com/Justintaa/LastBite/actions/workflows/ci.yml/badge.svg)](https://github.com/Justintaa/LastBite/actions/workflows/ci.yml)

LastBite is a full-stack Django web application that helps reduce food waste. Businesses list discounted food, and customers browse, bid on, and buy it.

**Live demo:** https://lastbite-4tyb.onrender.com
*(Free-tier hosting: the first load can take 30 to 50 seconds if the app has been idle.)*

## Features

* Customer and business registration and login, with separate flows for each role
* Business dashboard for managing listings and products, plus an editable public business page
* Dynamic pricing that lowers a product's price as its end time gets closer
* Bidding on eligible products
* Shopping cart, Stripe checkout, and order history
* Customer dashboard with nearby listings and businesses

## Tech Stack

* **Backend:** Python, Django
* **Database:** PostgreSQL
* **Frontend:** HTML, CSS, JavaScript, Django Templates
* **Payments:** Stripe API
* **Testing and CI:** Django test framework, GitHub Actions
* **Deployment:** Docker, Docker Compose, Render, Gunicorn, WhiteNoise

## What I Worked On

LastBite was a team academic project. My main contributions:

* Sign-up and login flows, and database models
* The business side: dashboard, account creation, and editable public business page
* Production deployment on Render with Docker, Gunicorn, WhiteNoise, and PostgreSQL
* The automated test suite and CI workflow

## Getting Started

You need Git and Docker with Docker Compose.

1. Clone the repository and open the app folder:

```bash
git clone https://github.com/Justintaa/LastBite.git
cd LastBite/final-project-team-7-main
```

2. Create your environment file, then update the values in `.env`:

```bash
cp .env.example .env
```

3. Build and start the app:

```bash
docker compose up --build
```

4. Open http://localhost:8000

On startup, `entrypoint.sh` waits for PostgreSQL, runs migrations, collects static files, and starts the server.

## Running the Tests

The suite has 17 tests covering dynamic pricing, bidding rules, placing bids, and login and logout. With the app running, open a second terminal in `final-project-team-7-main` and run:

```bash
docker compose exec web python manage.py test
```

GitHub Actions runs the same suite against PostgreSQL on every push to `main` and on every pull request.

## Environment Variables

| Variable | Description |
| --- | --- |
| `POSTGRES_DB` | PostgreSQL database name |
| `POSTGRES_USER` | PostgreSQL user |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `POSTGRES_HOST` | PostgreSQL host (defaults to `db`) |
| `POSTGRES_PORT` | PostgreSQL port (defaults to `5432`) |
| `DJANGO_DEBUG` | `1` for local development, `0` in production |
| `DJANGO_SECRET_KEY` | Django secret key |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of allowed hosts |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated list of trusted origins, including `https://` |
| `DJANGO_ENV` | `production` runs Gunicorn; leave blank for the Django development server |
| `STRIPE_PUBLISHABLE_KEY` | Stripe publishable key |
| `STRIPE_SECRET_KEY` | Stripe secret key |

Do not commit a real `.env` file.

## Project Structure

```text
.
├── .github/workflows/ci.yml       # Runs the tests on GitHub Actions
└── final-project-team-7-main/
    ├── business/                  # Listings, products, bidding, business pages
    ├── dashboard/                 # Customer dashboard
    ├── landing/                   # Landing page
    ├── market/                    # Cart, checkout, and orders
    ├── users/                     # Login and registration
    ├── config/                    # Django settings and URL routing
    ├── templates/                 # Shared HTML templates
    ├── static/                    # Static files
    ├── compose.yaml               # Docker Compose configuration
    ├── Dockerfile
    └── entrypoint.sh              # Startup script
```

## Future Improvements

* Add tests for the cart and checkout flow
* Add stronger form validation and error handling
* Improve mobile responsiveness
* Add search and filters for listings
* Add clearer notifications for checkout and bidding
