# AI ROMA CAFFEE — First Synopsis

**Project Title:** AI Roma Caffee — AI-Powered Smart Café Ordering System  
**Submitted By:** [Your Name]  
**Course:** [Your Course Name]  
**Guided By:** [Guide Name]  
**Academic Year:** 2025–2026

---

## 1. Problem Definition and Possible Solutions

### Problem Statement

Traditional cafés rely on manual processes for order-taking, payment handling, and customer interaction, which leads to long wait times, human errors, and an overall poor customer experience. Café owners also lack real-time tools to manage menus, monitor orders, and understand customer preferences. Most existing café websites are static and offer no intelligent features like chatbot assistance or smart product recommendations.

### Proposed Solution

**AI Roma Caffee** is a full-stack, AI-enhanced web-based café ordering and management system that solves these problems by offering:

- A dynamic digital menu with real-time item management by the admin.
- A seamless cart-to-checkout ordering workflow with multi-method payments (Card, UPI, COD).
- An AI chatbot ("Roma") that answers customer queries about the menu, pricing, hours, and more.
- AI-powered smart recommendations at checkout that suggest complementary items based on the customer's cart.
- A comprehensive admin dashboard for managing menu items, orders, and payment records.
- Secure role-based authentication for customers and administrators.

---

## 2. Technologies to be Used

| Layer | Technology | Purpose |
|---|---|---|
| Language | Python 3.x | Backend logic and routing |
| Framework | Flask + Jinja2 | Web framework and templating |
| Database | SQLite via SQLAlchemy ORM | Data storage and management |
| Authentication | Flask-Login + Werkzeug | Sessions and password hashing |
| Frontend | HTML5, CSS3, JavaScript (ES6) | UI structure, styling, and interactivity |
| AI Module | Rule-based NLP (Python) | Chatbot and recommendation engine |
| Version Control | Git | Source code tracking |

---

## 3. Front End

The frontend uses a **dark-luxe café aesthetic** with warm gold accents, glassmorphism panels, and high-quality imagery. It consists of **13 HTML templates** extending a shared base layout (`base.html`):

- **index.html** — Hero landing page with café branding
- **menu.html** — Dynamic menu with category filters, cart sidebar, and spin-the-wheel gamification
- **login.html / register.html** — User authentication forms
- **checkout.html** — Order summary, AI recommendations, tabbed payment form (Card/UPI/COD)
- **my_orders.html** — Order history with status tracking
- **admin.html** — Full admin dashboard for menu, orders, and payments
- **about.html, gallery.html, contact.html, services.html, testimonials.html** — Informational pages

Key features include a JavaScript-powered cart, a floating AI chatbot widget, an interactive spin-the-wheel discount feature, and AI recommendation cards at checkout.

---

## 4. Back End

The backend follows an **MVC-style architecture** built on Flask:

- **`models.py`** — 5 SQLAlchemy models (User, MenuItem, Order, OrderItem, Payment)
- **`app.py`** — 20+ route handlers for all user and admin operations
- **`config.py`** — Centralized app configuration
- **`seed.py`** — Prepopulates the database with 2 users and 27 premium menu items

Key backend features:

- **Authentication:** Registration, login/logout, PBKDF2 password hashing, `@admin_required` decorator
- **Order Pipeline:** Cart → AJAX order submission → Order created → Checkout → Payment → Status update
- **Payment Processing:** Server-side validation for Card (16-digit, CVV, expiry), UPI (format check), and COD
- **AI Chatbot:** 15+ intent categories matched via keyword lists with rich HTML responses
- **AI Recommendations:** Category-pairing algorithm suggests 4 complementary items at checkout

---

## 5. Project Timeline

| Week | Phase | Activities |
|---|---|---|
| 1–2 | Requirement Analysis | Define scope, select tech stack, prepare synopsis |
| 3 | Database Design | ER diagram, define tables and relationships |
| 4–5 | Backend Development | Flask setup, models, authentication, admin routes |
| 6–7 | Frontend Development | 13 templates, responsive CSS, dark-luxe theme |
| 8 | Order & Payment Module | Cart logic, checkout, multi-method payment |
| 9 | AI Module | Chatbot (15+ intents), recommendation engine |
| 10 | Gamification & Polish | Spin-the-wheel, animations, input validation |
| 11 | Testing & Debugging | Functional testing, bug fixes, edge cases |
| 12 | Documentation | Final report, walkthrough, submission |

---

## 6. Development Strategy to be Followed

The project follows an **Agile iterative** approach — building the system incrementally in functional modules, testing each before moving to the next.

**Why Agile:** Allows early delivery of working features, flexibility to adapt to changes (e.g., adding payment validation mid-project), and regular testing at each stage.

**Phases:**

```
Planning & DB Design → Backend Core & Auth → Frontend UI → Order & Payment → AI Features → Testing & Delivery
```

**Practices:** Git version control, modular file structure (models, routes, config, templates, static assets), and seed scripts for reproducible test data.

---

## 7. Literature Overview

The food industry has gradually moved from manual, counter-based ordering to digital systems over the last few years. Studies like that of Sethi and Kaur (2019) have shown that web-based ordering reduces human errors and tends to increase order values because customers explore more when they can see a well-presented visual menu. Platforms like Zomato and Swiggy have popularised this shift, but AI Roma Caffee takes a different route — it gives the café its own ordering system, avoiding third-party commissions while keeping full control over the experience. On the technology side, Flask was chosen as the backend framework because of its lightweight and flexible nature. Grinberg (2018) describes it as a micro-framework that provides just enough to get a web app running without unnecessary complexity, which suits a focused, single-café application like this one.

A key highlight of this project is the AI chatbot "Roma," built directly into the website. Brandtzaeg and Følstad (2017) found that users prefer chatbots for quick, everyday queries — things like "What's on the menu?" or "What are your timings?" — because they get instant answers without searching through pages. Roma uses keyword matching to handle 15+ such intents, making customer interaction smooth and available round the clock. Similarly, the system uses a category-pairing recommendation engine at checkout. Research by Li et al. (2021) shows that suggesting complementary food items can boost order values by 15–20%. In AI Roma Caffee, if a customer orders a coffee, the system suggests a matching dessert or waffle — a simple but effective technique borrowed from e-commerce.

On the security side, storing passwords safely is a basic but critical requirement. OWASP (2023) recommends algorithms like PBKDF2 with SHA-256 for hashing passwords, which is exactly what AI Roma Caffee uses through the Werkzeug library. Each password is salted and hashed before storage, making it extremely difficult to reverse-engineer. Combined with Flask-Login for session handling, the system ensures user and admin accounts stay protected.

**References:**
1. Sethi, M. & Kaur, G. (2019). Online Food Ordering System. *IJCSE.*
2. Grinberg, M. (2018). *Flask Web Development.* O'Reilly Media.
3. Brandtzaeg, P. B. & Følstad, A. (2017). Why People Use Chatbots. *Springer.*
4. Li, X. et al. (2021). Food Recommendation Systems. *Expert Systems with Applications.*
5. OWASP Foundation (2023). Password Storage Cheat Sheet.

---

## 8. DFD Level-0 / ER Diagram

### DFD Level-0 (Context Diagram)

```
  ┌──────────┐                                    ┌──────────┐
  │          │── Register/Login ─────────────────►│          │
  │          │── Browse Menu ───────────────────►│          │
  │ CUSTOMER │── Place Order ──────────────────►│ AI ROMA  │──── CRUD ────►┌──────────┐
  │          │── Make Payment ─────────────────►│ CAFFEE   │               │  SQLite  │
  │          │── Chat with Bot ────────────────►│ SYSTEM   │◄─────────────┘  Database │
  │          │◄── Responses / Confirmations ────│          │               └──────────┘
  └──────────┘                                    │          │
  ┌──────────┐                                    │          │
  │  ADMIN   │── Manage Menu / Orders / Payments►│          │
  │          │◄── Dashboard Data ───────────────│          │
  └──────────┘                                    └──────────┘
```

### ER Diagram — Entities & Relationships

| Entity | Key Attributes | Relationships |
|---|---|---|
| **User** | id, username, email, password_hash, role | 1:N → Orders, 1:N → Payments |
| **MenuItem** | id, name, description, price, image_url, category, is_available | 1:N → OrderItems |
| **Order** | id, user_id (FK), total_price, status, created_at | N:1 → User, 1:N → OrderItems, 1:1 → Payment |
| **OrderItem** | id, order_id (FK), menu_item_id (FK), quantity, price_at_time | N:1 → Order, N:1 → MenuItem |
| **Payment** | id, order_id (FK), user_id (FK), method, transaction_id, amount, status, paid_at | N:1 → Order, N:1 → User |

---

## 9. Use Case Diagrams

### Customer Use Cases

| UC | Use Case | Description |
|---|---|---|
| UC1 | Register / Login | Create account or authenticate with credentials |
| UC2 | Browse Menu | View available items filtered by category |
| UC3 | Add to Cart & Place Order | Build a cart and submit the order |
| UC4 | Make Payment | Pay via Card, UPI, or Cash on Delivery |
| UC5 | View Order History | See past orders with status and details |
| UC6 | Chat with AI Bot | Ask questions and get instant responses |
| UC7 | Spin the Wheel | Win random discounts on orders ≥ ₹500 |
| UC8 | View AI Recommendations | See suggested items at checkout |

### Admin Use Cases

| UC | Use Case | Description |
|---|---|---|
| UC9 | Admin Login | Authenticate as admin |
| UC10 | Manage Menu Items | Add, edit, or delete menu items |
| UC11 | Manage Orders | View all orders, update status, or delete |
| UC12 | View Payment Logs | Monitor all transactions |

---

## 10. Module Descriptions

### Module 1: User Authentication
Handles registration, login/logout, and session management. Uses Werkzeug password hashing and Flask-Login for secure sessions. A custom `@admin_required` decorator restricts admin-only routes.

### Module 2: Menu Management
Allows the admin to add, edit, and delete menu items with fields like name, description, price, image URL, and category. Items can be toggled as available/unavailable. The seed script prepopulates 27 items across 5 categories.

### Module 3: Cart & Order Processing
A client-side JavaScript cart lets users add items and adjust quantities. On placing an order, an AJAX request creates `Order` and `OrderItem` records in the database. Prices are captured at order time to preserve historical accuracy.

### Module 4: Payment Processing
Supports Card (16-digit validation, CVV, expiry), UPI (format check), and COD. Generates a unique transaction ID per payment. Both client-side and server-side validation are enforced.

### Module 5: AI Chatbot ("Roma")
A keyword-matching chatbot that handles 15+ intent categories (menu, recommendations, pricing, hours, location, ordering, etc.). Returns rich HTML responses with links and emoji.

### Module 6: AI Recommendations
At checkout, analyses the cart's categories and uses a pairing map to suggest complementary items. Filters out already-selected items, shuffles, and displays 4 suggestions with context-aware reasons.

### Module 7: Admin Dashboard
A centralised panel for managing menu items (CRUD), viewing/updating orders (status lifecycle), and monitoring payment records — all protected by admin-only access.

---

*Document prepared for academic synopsis submission.*
