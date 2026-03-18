# Shopkart Plus - Flipkart-Style E-commerce Website

Shopkart Plus is a high-fidelity e-commerce platform built with Flask, designed to replicate the elite user experience and visual parity of Flipkart. It features a robust product catalog, advanced user features, and a seamless checkout flow.

## 🚀 Features

- **Flipkart-Style UI**: A clean, responsive, and modern interface using Tailwind CSS.
- **Robust Image Proxying**: Uses `weserv.nl` proxy to ensure 100% image visibility, bypassing CORS and ORB restrictions.
- **Elite Navigation**: Post-login header with user dropdowns, wishlist shortcuts, and a dynamic category bar.
- **Product Catalog**: High-quality product listings with premium badges, detailed descriptions, and review/rating systems.
- **SuperCoins Loyalty Program**: Users earn 1 SuperCoin for every ₹100 spent.
- **Wishlist & Cart**: Full-featured wishlist and persistent cart functionality.
- **Address Management**: Interactive modal-based address editing during the checkout flow.
- **Secure Authentication**: User registration and login powered by Flask-Login and Bcrypt.
- **Dynamic Search**: Search for products, brands, and categories.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Database**: SQLite (SQLAlchemy ORM)
- **Frontend**: Tailwind CSS, Jinja2, Font Awesome
- **Authentication**: Flask-Login, Flask-Bcrypt
- **Validation**: Flask-WTF
- **Proxy Service**: weserv.nl for reliable image delivery

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/hkyt0404/ECOMMERCE-WEBSITE.git
   cd ECOMMERCE-WEBSITE
   ```

2. **Set up a virtual environment**:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database**:
   ```bash
   python seed.py
   ```

5. **Run the application**:
   ```bash
   python run.py
   ```
   The app will be available at `http://127.0.0.1:5000/`.

## 📂 Project Structure

- `app/`: Main application package.
  - `models.py`: Database models (User, Product, Category, Review, etc.).
  - `routes.py`: Application routes and logic.
  - `templates/`: Jinja2 templates for the frontend.
  - `auth.py`: Authentication logic.
- `seed.py`: Database initialization and sample data seeding.
- `run.py`: Entry point for running the application.
- `config.py`: Configuration settings.

## 📸 Image Reliability

The project uses a custom image proxying solution in `base.html` and other templates to ensure that external product images load consistently across all environments.

```javascript
onerror="this.src='https://images.weserv.nl/?url=' + this.src;"
```

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for any features or improvements!

## 📜 License

This project is open-source and available under the MIT License.
