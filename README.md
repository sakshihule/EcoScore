# EcoScore!

A Django-based web application that calculates and tracks **eco-scores** for plastic products, helping suppliers and retailers make environmentally conscious decisions.

## Features

- **Eco-Score Calculation** — Automatic scoring (0–100) based on plastic type, recyclability, transport mode, fuel type, and carbon footprint
- **Supplier Portal** — Register, manage products, and track environmental impact statistics
- **Retailer Portal** — Browse eco-friendly products, make purchases, and monitor sustainability metrics
- **Customer Homepage** — Search, filter, and sort products by eco-score, price, or category
- **Role-Based Authentication** — Separate login flows for suppliers and retailers with custom user model

## Tech Stack

- **Backend:** Django 5.0 (Python 3.12)
- **Database:** SQLite (development)
- **Frontend:** Django templates with Bootstrap

## Project Structure

```
EcoScore/
├── accounts/          # Custom user model & authentication
├── products/          # Product catalog & eco-score logic
├── suppliers/         # Supplier profiles & dashboard
├── retailers/         # Retailer profiles, purchases & dashboard
├── ecoscore/          # Project settings & URL configuration
├── templates/         # HTML templates
├── manage.py
├── requirements.txt
└── .gitignore
```

## Getting Started

### Prerequisites

- Python 3.10+

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/sakshihule/EcoScore.git
   cd EcoScore
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

6. Start the development server:
   ```bash
   python manage.py runserver
   ```

7. Open your browser at [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Eco-Score Breakdown

| Factor | Max Points | Description |
|---|---|---|
| Plastic Type | 30 | PET, HDPE, PP score highest (most recyclable) |
| Recyclability | 20 | Whether the product is recyclable |
| Transport Mode | 25 | Electric > Train > Ship > Truck > Air |
| Fuel Type | 15 | Electric > CNG > LNG > Diesel > Petrol |
| Carbon Footprint | 10 | Lower CO₂ emissions = higher score |

**Rating Scale:** Excellent (80+) · Good (60–79) · Fair (40–59) · Poor (<40)

## License

This project is open source and available under the [MIT License](LICENSE).
