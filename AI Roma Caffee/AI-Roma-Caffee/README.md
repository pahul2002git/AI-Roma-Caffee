# AI Roma Caffee

A premium coffee shop and bakery web application built with Flask. Features include user authentication, menu browsing, an ordering system, an AI-powered Chatbot for customer queries, and an Admin dashboard.

## Features
- **User Authentication**: Register, Login, and Logout functionality.
- **Menu System**: Categories including Signature Coffees, Artisan Shakes, Patisserie, and Waffles.
- **Order Management**: Add items to a cart, place orders, and choose from diverse payment options (Card, UPI, COD).
- **Admin Dashboard**: Manage menu items, update order statuses, and view recent payments.
- **AI Recommendations & Chatbot**: Built-in Roma AI assistant to guide customers. Smart item pairing and suggestions during checkout.

## Setup Instructions

Follow these steps to clone and run the project locally.

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/AI-Roma-Caffee.git
cd AI-Roma-Caffee
```

### 2. Set Up a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize and Seed the Database
To populate the database with the core menu items and an initial admin user:
```bash
python seed.py
```
*(Note: Merely running `app.py` directly will auto-create the database file, but running `seed.py` ensures the menu showcases properly without manual admin entry).*

### 5. Run the Application
```bash
python app.py
```
The application will be accessible at: `http://127.0.0.1:5000`

### Admin Access
If you ran `seed.py`, an initial admin account is created.
- **Username**: `admin`
- **Password**: `admin123`

*(Important: Remember to change your admin password in a production environment).*

## Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
