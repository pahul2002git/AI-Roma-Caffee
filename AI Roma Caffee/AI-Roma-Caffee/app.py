from flask import Flask, render_template, redirect, url_for, request, flash, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, MenuItem, Order, OrderItem, Payment
from config import Config
from functools import wraps
import random, string
import os
# Pin the instance folder to this project so running app.py directly
# and importing as a module both use the same SQLite file.
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, 'instance')
os.makedirs(INSTANCE_DIR, exist_ok=True)

app = Flask(__name__, instance_path=INSTANCE_DIR)
app.config.from_object(Config)

db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(User, int(user_id))
    except (TypeError, ValueError):
        return None

# Decorator for Admin access
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    items = MenuItem.query.filter_by(is_available=True).order_by(MenuItem.category, MenuItem.id).all()
    if not items:
        # Fallback guard: if availability flags are accidentally disabled,
        # still show menu content instead of a blank page.
        items = MenuItem.query.order_by(MenuItem.category, MenuItem.id).all()
        if items:
            app.logger.warning('No available menu items found; falling back to all menu items.')
    return render_template('menu.html', items=items)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('index'))
        flash('Invalid username or password', 'danger')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = (request.form.get('username') or '').strip()
        email = (request.form.get('email') or '').strip()
        password = request.form.get('password') or ''

        if not username or not email or not password:
            flash('Username, email, and password are required.', 'danger')
            return redirect(url_for('register'))
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'danger')
            return redirect(url_for('register'))
        if User.query.filter_by(email=email).first():
            flash('Email already exists', 'danger')
            return redirect(url_for('register'))
            
        user = User(username=username, email=email)
        user.set_password(password)
        try:
            db.session.add(user)
            db.session.commit()
        except Exception:
            db.session.rollback()
            flash('Unable to register right now. Please try again.', 'danger')
            return redirect(url_for('register'))
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/testimonials')
def testimonials():
    return render_template('testimonials.html')

# Order API — creates order then redirects to payment
@app.route('/place_order', methods=['POST'])
def place_order():
    if not current_user.is_authenticated:
        return jsonify({'error': 'Please login to place an order.'}), 401

    data = request.get_json(silent=True) or {}
    cart_items = data.get('items') or {}
    if not isinstance(cart_items, dict) or not cart_items:
        return jsonify({'error': 'Your cart is empty.'}), 400

    line_items = []
    total_price = 0.0
    for item_id, item_data in cart_items.items():
        try:
            menu_item_id = int(item_id)
        except (TypeError, ValueError):
            continue
        if not isinstance(item_data, dict):
            continue
        try:
            qty = int(item_data.get('qty', 0))
        except (TypeError, ValueError):
            continue
        if qty <= 0:
            continue

        menu_item = db.session.get(MenuItem, menu_item_id)
        if not menu_item or not menu_item.is_available:
            continue

        line_items.append((menu_item, qty))
        total_price += menu_item.price * qty

    if not line_items:
        return jsonify({'error': 'No valid menu items were selected.'}), 400

    try:
        order = Order(user_id=current_user.id, total_price=total_price, status='Awaiting Payment')
        db.session.add(order)
        db.session.flush()

        for menu_item, qty in line_items:
            order_item = OrderItem(
                order_id=order.id,
                menu_item_id=menu_item.id,
                quantity=qty,
                price_at_time=menu_item.price
            )
            db.session.add(order_item)

        db.session.commit()
        return jsonify({'success': True, 'order_id': order.id, 'redirect': f'/checkout/{order.id}'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Something went wrong: ' + str(e)}), 500

# Checkout / Payment page
@app.route('/checkout/<int:order_id>')
@login_required
def checkout(order_id):
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('index'))
    if order.status == 'Paid':
        flash('This order is already paid.', 'success')
        return redirect(url_for('my_orders'))

    # AI Suggestions — smart pairing based on categories in the cart
    cart_item_ids = [oi.menu_item_id for oi in order.items if oi.menu_item_id]
    cart_categories = sorted({oi.menu_item.category for oi in order.items if oi.menu_item and oi.menu_item.category})

    # Category pairing rules (what goes well together)
    pairings = {
        'Signature Coffee': ['Patisserie', 'Waffles & Pancakes'],
        'Artisan Shake': ['Waffles & Pancakes', 'Patisserie'],
        'Patisserie': ['Signature Coffee', 'Artisan Shake'],
        'Waffles & Pancakes': ['Signature Coffee', 'Artisan Shake', 'Seasonal Special'],
        'Seasonal Special': ['Signature Coffee', 'Patisserie'],
    }

    # Build list of suggested categories (complementary first, then same)
    suggest_cats = []
    for cat in cart_categories:
        for paired in pairings.get(cat, []):
            if paired not in suggest_cats and paired not in cart_categories:
                suggest_cats.append(paired)
    # Also add same-category items user hasn't picked
    for cat in cart_categories:
        if cat not in suggest_cats:
            suggest_cats.append(cat)

    suggestions = []
    if suggest_cats:
        query = MenuItem.query.filter(
            MenuItem.category.in_(suggest_cats),
            MenuItem.is_available.is_(True)
        )
        if cart_item_ids:
            query = query.filter(MenuItem.id.notin_(cart_item_ids))
        suggestions = query.all()

    # Shuffle and limit to 4
    random.shuffle(suggestions)
    suggestions = suggestions[:4]

    # Generate smart reason for each suggestion
    reason_map = {
        'Signature Coffee': '☕ Perfect alongside your order',
        'Artisan Shake': '🥤 A refreshing complement',
        'Patisserie': '🥐 Pairs beautifully with your drinks',
        'Waffles & Pancakes': '🧇 Sweet match for your picks',
        'Seasonal Special': '✨ Limited edition — try it today',
    }
    for s in suggestions:
        s.ai_reason = reason_map.get(s.category, '🌟 Roma AI recommends this')

    return render_template('checkout.html', order=order, suggestions=suggestions)

# Process payment
@app.route('/process_payment', methods=['POST'])
@login_required
def process_payment():
    order_id_raw = (request.form.get('order_id') or '').strip()
    method = request.form.get('payment_method')
    if not order_id_raw.isdigit():
        flash('Invalid order ID.', 'danger')
        return redirect(url_for('my_orders'))

    order_id = int(order_id_raw)
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('index'))
    if order.status == 'Paid':
        flash('This order has already been paid.', 'success')
        return redirect(url_for('my_orders'))

    # Generate fake transaction ID
    txn_id = 'TXN' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))

    card_last_four = None
    card_holder = None
    upi_id = None

    if method == 'card':
        card_number = request.form.get('card_number', '').replace(' ', '')
        card_holder = request.form.get('card_holder', '').strip()
        expiry = request.form.get('card_expiry', '').strip()
        cvv = request.form.get('card_cvv', '').strip()

        # Validations
        if not card_number.isdigit() or len(card_number) != 16:
            flash('Card number must be exactly 16 digits.', 'danger')
            return redirect(url_for('checkout', order_id=order.id))
        if not card_holder or len(card_holder) < 2:
            flash('Please enter a valid cardholder name.', 'danger')
            return redirect(url_for('checkout', order_id=order.id))
        if not expiry or len(expiry) != 5 or expiry[2] != '/':
            flash('Expiry must be in MM/YY format.', 'danger')
            return redirect(url_for('checkout', order_id=order.id))
        if not cvv.isdigit() or len(cvv) != 3:
            flash('CVV must be exactly 3 digits.', 'danger')
            return redirect(url_for('checkout', order_id=order.id))

        card_last_four = card_number[-4:]

    elif method == 'upi':
        upi_id = request.form.get('upi_id', '').strip()
        if not upi_id or '@' not in upi_id:
            flash('Please enter a valid UPI ID (e.g. name@upi).', 'danger')
            return redirect(url_for('checkout', order_id=order.id))

    elif method == 'cod':
        pass  # No validation needed
    else:
        flash('Please select a payment method.', 'danger')
        return redirect(url_for('checkout', order_id=order.id))

    # Save payment
    payment = Payment(
        order_id=order.id,
        user_id=current_user.id,
        method=method,
        card_last_four=card_last_four,
        card_holder=card_holder,
        upi_id=upi_id,
        transaction_id=txn_id,
        amount=order.total_price,
        status='Success'
    )
    try:
        db.session.add(payment)
        order.status = 'Paid'
        db.session.commit()
    except Exception:
        db.session.rollback()
        flash('Payment could not be processed. Please try again.', 'danger')
        return redirect(url_for('checkout', order_id=order.id))

    flash(f'Payment successful! Transaction ID: {txn_id}', 'success')
    return redirect(url_for('my_orders'))

# User Orders
@app.route('/my_orders')
@login_required
def my_orders():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('my_orders.html', orders=orders)

# Admin Dashboard
@app.route('/admin')
@admin_required
def admin_dashboard():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    items = MenuItem.query.order_by(MenuItem.category, MenuItem.id).all()
    payments = Payment.query.order_by(Payment.paid_at.desc()).all()
    return render_template('admin.html', orders=orders, items=items, payments=payments)

# Admin: Add Menu Item
@app.route('/admin/add_item', methods=['POST'])
@admin_required
def admin_add_item():
    name = request.form.get('name', '').strip()
    description = request.form.get('description', '').strip()
    price = request.form.get('price', '0')
    image_url = request.form.get('image_url', '').strip()
    category = request.form.get('category', '').strip()

    if not name or not price:
        flash('Name and price are required.', 'danger')
        return redirect(url_for('admin_dashboard'))
    try:
        parsed_price = float(price)
    except (TypeError, ValueError):
        flash('Price must be a valid number.', 'danger')
        return redirect(url_for('admin_dashboard'))
    if parsed_price <= 0:
        flash('Price must be greater than 0.', 'danger')
        return redirect(url_for('admin_dashboard'))

    item = MenuItem(
        name=name,
        description=description,
        price=parsed_price,
        image_url=image_url,
        category=category,
        is_available=True
    )
    try:
        db.session.add(item)
        db.session.commit()
    except Exception:
        db.session.rollback()
        flash('Could not add menu item. Please try again.', 'danger')
        return redirect(url_for('admin_dashboard'))
    flash(f'Menu item "{name}" added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

# Admin: Edit Menu Item
@app.route('/admin/edit_item/<int:item_id>', methods=['POST'])
@admin_required
def admin_edit_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    name = (request.form.get('name') or item.name or '').strip()
    if not name:
        flash('Item name is required.', 'danger')
        return redirect(url_for('admin_dashboard'))
    try:
        parsed_price = float(request.form.get('price', item.price))
    except (TypeError, ValueError):
        flash('Price must be a valid number.', 'danger')
        return redirect(url_for('admin_dashboard'))
    if parsed_price <= 0:
        flash('Price must be greater than 0.', 'danger')
        return redirect(url_for('admin_dashboard'))

    item.name = name
    item.description = (request.form.get('description') or item.description or '').strip()
    item.price = parsed_price
    item.image_url = (request.form.get('image_url') or item.image_url or '').strip()
    item.category = (request.form.get('category') or item.category or '').strip()
    item.is_available = request.form.get('is_available') == 'on'
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        flash('Could not update menu item. Please try again.', 'danger')
        return redirect(url_for('admin_dashboard'))
    flash(f'Menu item "{item.name}" updated!', 'success')
    return redirect(url_for('admin_dashboard'))

# Admin: Delete Menu Item
@app.route('/admin/delete_item/<int:item_id>', methods=['POST'])
@admin_required
def admin_delete_item(item_id):
    item = MenuItem.query.get_or_404(item_id)
    name = item.name
    try:
        if item.order_items:
            item.is_available = False
            db.session.commit()
            flash(f'Menu item "{name}" is part of past orders, so it was marked unavailable instead of deleted.', 'warning')
            return redirect(url_for('admin_dashboard'))
        db.session.delete(item)
        db.session.commit()
        flash(f'Menu item "{name}" deleted.', 'success')
    except Exception:
        db.session.rollback()
        flash('Could not delete menu item. Please try again.', 'danger')
    return redirect(url_for('admin_dashboard'))

# Admin: Update Order Status
@app.route('/admin/update_order/<int:order_id>', methods=['POST'])
@admin_required
def admin_update_order(order_id):
    order = Order.query.get_or_404(order_id)
    new_status = request.form.get('status', order.status)
    allowed_statuses = {'Awaiting Payment', 'Paid', 'Preparing', 'Ready', 'Delivered', 'Cancelled'}
    if new_status not in allowed_statuses:
        flash('Invalid status selected.', 'danger')
        return redirect(url_for('admin_dashboard'))
    order.status = new_status
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        flash('Could not update order status. Please try again.', 'danger')
        return redirect(url_for('admin_dashboard'))
    flash(f'Order #{order.id} status updated to "{new_status}".', 'success')
    return redirect(url_for('admin_dashboard'))

# Admin: Delete Order
@app.route('/admin/delete_order/<int:order_id>', methods=['POST'])
@admin_required
def admin_delete_order(order_id):
    order = Order.query.get_or_404(order_id)
    try:
        # Delete associated payments and order items
        Payment.query.filter_by(order_id=order.id).delete()
        OrderItem.query.filter_by(order_id=order.id).delete()
        db.session.delete(order)
        db.session.commit()
    except Exception:
        db.session.rollback()
        flash(f'Could not delete order #{order_id}. Please try again.', 'danger')
        return redirect(url_for('admin_dashboard'))
    flash(f'Order #{order_id} deleted.', 'success')
    return redirect(url_for('admin_dashboard'))

# AI Roma Chatbot
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
chatbot_model = None

if GEMINI_API_KEY:
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        
        generation_config = {
            "temperature": 0.5,
            "top_p": 0.95,
            "top_k": 64,
            "max_output_tokens": 512,
        }

        system_instruction = """You are Roma, the highly helpful and enthusiastic AI assistant for AIRomaCafe. You are currently integrated into the cafe's website.
Always be polite, use emojis naturally (like ☕, ✨, 🥐, 🧇), and provide structured HTML responses if you need to use formatting like bolding or providing links.
Do NOT use Markdown formatting for links or bold text, use raw HTML tags instead (e.g., <b>bold</b>, <i>italic</i>, <a href='/menu' style='color:#f6d18b;'>Link</a>).

Here is our Cafe's Information:
- Hours: Open daily from 7:00 AM - 11:00 PM.
- Location: 91 Glow Avenue, Mocha District.
- Payments: We accept UPI, Credit/Debit Cards, and Cash on Delivery.
- WiFi: Free high-speed WiFi and power pods available.
- Contact: hello@airomacafe.com or via the Contact page.

Site Links you can give users:
- /menu (Menu Page)
- /login (Login Page)
- /register (Registration Page)
- /my_orders (Orders History Page)
- /contact (Contact Us Page)

Menu Overview:
- Signature Coffees (₹440-₹580)
- Artisan Shakes (₹590-₹650) 
- French Patisserie / Desserts (₹380-₹520)
- Waffles & Pancakes (₹420-₹590)

When suggesting items, you can recommend: Saffron Gold Latte, Ferrero Royale Shake, and Burnt Basque Cheesecake.
If the user asks a question not related to the cafe or its operations, politely steer the conversation back to coffee, cafe services, or the menu. Keep your responses concise and optimized for a floating chat widget.
"""

        chatbot_model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            generation_config=generation_config,
            system_instruction=system_instruction
        )
    except Exception as e:
        app.logger.warning(f"Failed to initialize Gemini model: {e}")

@app.route('/chatbot', methods=['POST'])
def chatbot():
    data = request.get_json(silent=True) or {}
    msg = (data.get('message', '') or '').strip()

    if not msg:
        return jsonify({'reply': "Please type a message and I'll help you out! ☕"})

    # Try Gemini if model is loaded
    if chatbot_model:
        try:
            # Load chat history from session
            if 'chat_history' not in session:
                session['chat_history'] = []
            
            history = session['chat_history']
            
            # Format history for Gemini ChatSession
            formatted_history = []
            for item in history:
                formatted_history.append({
                    "role": item["role"],
                    "parts": [item["parts"]]
                })

            chat = chatbot_model.start_chat(history=formatted_history)
            response = chat.send_message(msg)
            
            # Clean up Markdown backticks if the model accidentally generates them
            reply_text = response.text.replace("```html", "").replace("```", "").strip()
            
            # Update session history
            history.append({"role": "user", "parts": msg})
            history.append({"role": "model", "parts": reply_text})
            # Keep only the last 10 messages (5 pairs) to avoid blowing up session cookie size
            session['chat_history'] = history[-10:]
            session.modified = True
            
            return jsonify({'reply': reply_text})
        except Exception as e:
            app.logger.error(f"Gemini Chatbot error: {e}")
            # Fallback to keywords on error

    # --- FALLBACK: Keyword Logic ---
    msg_lower = msg.lower()

    # Greeting
    if any(w in msg_lower for w in ['hi', 'hello', 'hey', 'hola', 'good morning', 'good evening']):
        return jsonify({'reply': "Hey there! Welcome to AIRomaCafe ☕✨ I'm Roma, your AI assistant. How can I help you today?"})

    # Menu / recommendations
    if any(w in msg_lower for w in ['menu', 'items', 'what do you serve', 'what do you have', 'food', 'drinks', 'options']):
        return jsonify({'reply': "We have a premium selection of Signature Coffees, Artisan Shakes, French Patisserie, Waffles & Pancakes, and Seasonal Specials! 🍰☕ Check out our full menu <a href='/menu' style='color:#f6d18b;'>here</a>."})

    if any(w in msg_lower for w in ['recommend', 'suggest', 'best', 'popular', 'favourite', 'favorite', 'try']):
        return jsonify({'reply': "Our guests love the <b>Saffron Gold Latte</b> (₹580), <b>Ferrero Royale Shake</b> (₹650), and the <b>Burnt Basque Cheesecake</b> (₹520)! All handcrafted with premium ingredients ✨"})

    if any(w in msg_lower for w in ['coffee', 'latte', 'cappuccino', 'espresso', 'mocha']):
        return jsonify({'reply': "We have 6 Signature Coffees — from the luxurious Saffron Gold Latte to the classic Velvet Truffle Cappuccino. All brewed with single-origin beans! ☕ <a href='/menu' style='color:#f6d18b;'>View Coffees</a>"})

    if any(w in msg_lower for w in ['cake', 'dessert', 'sweet', 'pastry', 'patisserie', 'cheesecake', 'macaron']):
        return jsonify({'reply': "Our Patisserie section has 7 handcrafted treats — Opera Cake, Crème Brûlée, Macaron Towers, and more! 🥐 <a href='/menu' style='color:#f6d18b;'>See Desserts</a>"})

    if any(w in msg_lower for w in ['waffle', 'pancake', 'churro']):
        return jsonify({'reply': "We serve Belgian Brioche Waffles, Soufflé Pancake Stacks, Churro Waffle Bites, and Red Velvet Waffles! 🧇 Prices from ₹420–₹590."})

    if any(w in msg_lower for w in ['shake', 'milkshake', 'frappe', 'smoothie', 'matcha']):
        return jsonify({'reply': "Our Artisan Shakes are legendary — try the Ferrero Royale, Dark Choco Espresso, or the Matcha Ceremonial Shake! 🥤 Prices from ₹590–₹650."})

    # Pricing
    if any(w in msg_lower for w in ['price', 'cost', 'how much', 'expensive', 'cheap', 'affordable', 'budget']):
        return jsonify({'reply': "Our items range from ₹380 to ₹720. Coffees start at ₹440, desserts from ₹380, and our shakes from ₹590. Premium quality at every price point! 💰"})

    # Order related
    if any(w in msg_lower for w in ['order', 'cart', 'buy', 'purchase', 'checkout']):
        return jsonify({'reply': "To place an order: Visit our <a href='/menu' style='color:#f6d18b;'>Menu</a>, add items to your cart, and click Place Order! You'll need to be <a href='/login' style='color:#f6d18b;'>logged in</a>. 🛒"})

    if any(w in msg_lower for w in ['track', 'status', 'my order', 'order history', 'past order', 'previous order']):
        return jsonify({'reply': "You can view all your past orders on the <a href='/my_orders' style='color:#f6d18b;'>My Orders</a> page. Each order shows the status, items, and total! 📋"})

    # Hours & location
    if any(w in msg_lower for w in ['hour', 'timing', 'open', 'close', 'when', 'time']):
        return jsonify({'reply': "We're open daily from <b>7:00 AM – 11:00 PM</b> ☀️🌙 Come early for breakfast waffles or late for our signature evening brews!"})

    if any(w in msg_lower for w in ['location', 'address', 'where', 'find you', 'directions', 'map']):
        return jsonify({'reply': "Find us at <b>91 Glow Avenue, Mocha District</b> ☕📍 You can also reach us via our <a href='/contact' style='color:#f6d18b;'>Contact page</a>."})

    # Account
    if any(w in msg_lower for w in ['register', 'sign up', 'create account', 'new account']):
        return jsonify({'reply': "Creating an account is quick and free! <a href='/register' style='color:#f6d18b;'>Register here</a> and start ordering in seconds! ✨"})

    if any(w in msg_lower for w in ['login', 'sign in', 'log in', 'account']):
        return jsonify({'reply': "You can <a href='/login' style='color:#f6d18b;'>login here</a>. If you don't have an account yet, <a href='/register' style='color:#f6d18b;'>register for free</a>! 🔑"})

    # Payment
    if any(w in msg_lower for w in ['pay', 'payment', 'upi', 'card', 'cash', 'wallet']):
        return jsonify({'reply': "We accept UPI, Credit/Debit Cards, and Cash on Delivery. All payments are secured! 💳"})

    # Contact & support
    if any(w in msg_lower for w in ['contact', 'email', 'phone', 'call', 'support', 'help']):
        return jsonify({'reply': "Reach us at <b>hello@airomacafe.com</b> or visit our <a href='/contact' style='color:#f6d18b;'>Contact page</a>. We respond within 24 hours! 📧"})

    # About
    if any(w in msg_lower for w in ['about', 'story', 'who are you', 'founded', 'history']):
        return jsonify({'reply': "AIRomaCafe was founded in 2018 with a vision of blending ambient design with premium coffee craft. Learn more <a href='/about' style='color:#f6d18b;'>about us</a>! 🏆"})

    # Events
    if any(w in msg_lower for w in ['event', 'party', 'booking', 'reservation', 'reserve', 'private', 'catering']):
        return jsonify({'reply': "We host private events, product launches, and catering services! Check our <a href='/services' style='color:#f6d18b;'>Services page</a> or <a href='/contact' style='color:#f6d18b;'>contact us</a> to book. 🎉"})

    # WiFi
    if any(w in msg_lower for w in ['wifi', 'internet', 'work', 'remote', 'laptop']):
        return jsonify({'reply': "Yes! We have high-speed WiFi, power pods, and quiet zones perfect for working or studying. Grab a latte and settle in! 💻☕"})

    # Thanks / bye
    if any(w in msg_lower for w in ['thank', 'thanks', 'thx', 'appreciate']):
        return jsonify({'reply': "You're welcome! Enjoy your time at AIRomaCafe ☕✨ Feel free to ask if you need anything else!"})

    if any(w in msg_lower for w in ['bye', 'goodbye', 'see you', 'later', 'take care']):
        return jsonify({'reply': "Goodbye! Come back soon for more glow and sweetness ✨🫶 Have a wonderful day!"})

    # Fallback
    return jsonify({'reply': "I'm not sure about that, but I'd love to help! You can ask me about our <b>menu</b>, <b>hours</b>, <b>ordering</b>, <b>location</b>, or <b>recommendations</b>. Or contact us at <a href='/contact' style='color:#f6d18b;'>our Contact page</a>! 💬"})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
