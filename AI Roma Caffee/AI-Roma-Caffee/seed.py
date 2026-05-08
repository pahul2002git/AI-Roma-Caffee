from app import app, db
from models import User, MenuItem

def seed_db():
    with app.app_context():
        db.create_all()

        # Users
        if not User.query.filter_by(role='admin').first():
            admin = User(username='admin', email='admin@airomacafe.com', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            print("Admin created: admin / admin123")

        if not User.query.filter_by(role='user').first():
            user = User(username='guest', email='guest@example.com', role='user')
            user.set_password('guest123')
            db.session.add(user)
            print("Guest created: guest / guest123")

        # Wipe existing menu items for a clean reseed
        MenuItem.query.delete()

        premium_items = [
            # ─── SIGNATURE COFFEES ────────────────────────────────────────────
            MenuItem(
                name='Saffron Gold Latte',
                description='Single-origin espresso, steamed oat milk, saffron syrup, edible gold dust.',
                price=580,
                image_url='https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=1200&q=80',
                category='Signature Coffee'
            ),
            MenuItem(
                name='Aurora Mocha',
                description='Double-shot espresso, amber cream, caramel drizzle, spun sugar cloud.',
                price=520,
                image_url='https://images.unsplash.com/photo-1572490122747-3968b75cc699?auto=format&fit=crop&w=1200&q=80',
                category='Signature Coffee'
            ),
            MenuItem(
                name='Velvet Truffle Cappuccino',
                description='Micro-foam espresso, cinnamon dust, shaved dark truffle chocolate.',
                price=490,
                image_url='https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&w=1200&q=80',
                category='Signature Coffee'
            ),
            MenuItem(
                name='Radiant Cold Brew',
                description='24-hour slow-steeped cold brew, vanilla bean cold foam, toasted coconut.',
                price=440,
                image_url='https://images.unsplash.com/photo-1461023058943-07fcbe16d735?auto=format&fit=crop&w=1200&q=80',
                category='Signature Coffee'
            ),
            MenuItem(
                name='Caramel Crunch Frappé',
                description='Blended espresso, artisan caramel sauce, toffee crumble, whipped cream.',
                price=550,
                image_url='https://images.unsplash.com/photo-1570968915860-54d5c301fa9f?auto=format&fit=crop&w=1200&q=80',
                category='Signature Coffee'
            ),
            MenuItem(
                name='Honey Almond Flat White',
                description='Silky ristretto, creamy almond milk, raw acacia honey swirl.',
                price=460,
                image_url='https://images.unsplash.com/photo-1534040385115-33dcb3acba5b?auto=format&fit=crop&w=1200&q=80',
                category='Signature Coffee'
            ),

            # ─── ARTISAN SHAKES ───────────────────────────────────────────────
            MenuItem(
                name='Ferrero Royale Shake',
                description='Hazelnut chocolate milkshake, Ferrero crumble, gold-dusted whipped dome.',
                price=650,
                image_url='https://images.unsplash.com/photo-1562440499-64c9a111f713?auto=format&fit=crop&w=1200&q=80',
                category='Artisan Shake'
            ),
            MenuItem(
                name='Black Sesame & Rose Shake',
                description='Creamy black sesame base, rose petal cream, silver dragée finish.',
                price=620,
                image_url='https://images.unsplash.com/photo-1619158401201-8fa932695178?auto=format&fit=crop&w=1200&q=80',
                category='Artisan Shake'
            ),
            MenuItem(
                name='Vanilla Bean Luxe Shake',
                description='Madagascan vanilla bean ice cream, cold brew espresso, salted cookie crumbs.',
                price=590,
                image_url='https://images.unsplash.com/photo-1497935586351-b67a49e012bf?auto=format&fit=crop&w=1200&q=80',
                category='Artisan Shake'
            ),
            MenuItem(
                name='Dark Choco Espresso Shake',
                description='72% cacao dark chocolate blended with espresso, topped with mocha foam.',
                price=640,
                image_url='https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?auto=format&fit=crop&w=1200&q=80',
                category='Artisan Shake'
            ),
            MenuItem(
                name='Matcha Ceremonial Shake',
                description='Ceremonial-grade matcha, oat milk, yuzu cream, sesame brittle.',
                price=610,
                image_url='https://images.unsplash.com/photo-1515823064-d6e0c04616a7?auto=format&fit=crop&w=1200&q=80',
                category='Artisan Shake'
            ),

            # ─── PATISSERIE & DESSERTS ────────────────────────────────────────
            MenuItem(
                name='Opera Cake',
                description='Six layers of joconde sponge, coffee buttercream, dark chocolate glaze.',
                price=480,
                image_url='https://images.unsplash.com/photo-1563729784474-d77dbb933a9e?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),
            MenuItem(
                name='Ispahan Macaron Tower',
                description='Rose, lychee & raspberry macarons, handcrafted in the French tradition.',
                price=720,
                image_url='https://images.unsplash.com/photo-1558326567-98ae2405596b?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),
            MenuItem(
                name='Crème Brûlée',
                description='Tahitian vanilla bean custard, caramelised amber sugar crust.',
                price=420,
                image_url='https://images.unsplash.com/photo-1470124182917-cc6e71b22ecc?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),
            MenuItem(
                name='Dark Velvet Tart',
                description='Dark chocolate ganache, sea salt caramel, almond sablé shell.',
                price=440,
                image_url='https://images.unsplash.com/photo-1486427944299-d1955d23e34d?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),
            MenuItem(
                name='Burnt Basque Cheesecake',
                description='Creamy San Sebastián-style cheesecake, caramelised top, berry coulis.',
                price=520,
                image_url='https://images.unsplash.com/photo-1614707267537-b85aaf00c4b7?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),
            MenuItem(
                name='Mille-Feuille',
                description='Buttery puff pastry, diplomat cream, vanilla bean icing, gold leaf.',
                price=490,
                image_url='https://images.unsplash.com/photo-1530373239216-42518e6b4063?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),
            MenuItem(
                name='Honeyed Madeleine Plate',
                description='Warm butter sponge madeleines, lavender honey dip, zested lemon sugar.',
                price=380,
                image_url='https://images.unsplash.com/photo-1627308595229-7830a5c91f9f?auto=format&fit=crop&w=1200&q=80',
                category='Patisserie'
            ),

            # ─── WAFFLES & PANCAKES ───────────────────────────────────────────
            MenuItem(
                name='Belgian Brioche Waffle',
                description='Liège-style brioche waffle, caramelised pearl sugar, Chantilly cream, fresh berries.',
                price=560,
                image_url='https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?auto=format&fit=crop&w=1200&q=80',
                category='Waffles & Pancakes'
            ),
            MenuItem(
                name='Churro Waffle Bites',
                description='Cinnamon churro-style waffle bites, Valrhona chocolate dipping sauce.',
                price=420,
                image_url='https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=1200&q=80',
                category='Waffles & Pancakes'
            ),
            MenuItem(
                name='Soufflé Pancake Stack',
                description='Japanese jiggly soufflé pancakes, maple syrup, blueberry compote, whipped mascarpone.',
                price=590,
                image_url='https://images.unsplash.com/photo-1464305795204-6f5bbfc7fb81?auto=format&fit=crop&w=1200&q=80',
                category='Waffles & Pancakes'
            ),
            MenuItem(
                name='Red Velvet Waffle',
                description='Cocoa-red velvet waffle, cream cheese drizzle, crushed raspberry dust.',
                price=510,
                image_url='https://images.unsplash.com/photo-1562376552-0d160a2f238d?auto=format&fit=crop&w=1200&q=80',
                category='Waffles & Pancakes'
            ),

            # ─── SEASONAL SPECIALS ────────────────────────────────────────────
            MenuItem(
                name='Frosted Jade Matcha',
                description='Ceremonial matcha cloud, oat milk, vanilla cream, edible gold dust.',
                price=520,
                image_url='https://images.unsplash.com/photo-1515823064-d6e0c04616a7?auto=format&fit=crop&w=1200&q=80',
                category='Seasonal Special'
            ),
            MenuItem(
                name='Ember Masala Chai',
                description='Whole spice-steeped chai, oat milk foam, cardamom sugar dust.',
                price=380,
                image_url='https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=1200&q=80',
                category='Seasonal Special'
            ),
            MenuItem(
                name='Citrus Glow Tonic',
                description='Cold espresso, yuzu tonic, basil nectar, citrus peel garnish.',
                price=440,
                image_url='https://images.unsplash.com/photo-1499636136210-6f4ee915583e?auto=format&fit=crop&w=1200&q=80',
                category='Seasonal Special'
            ),
            MenuItem(
                name='Red Velvet Layer Cake',
                description='Three tiers of cocoa-red sponge, whipped cream cheese frosting, rosette piping.',
                price=580,
                image_url='https://images.unsplash.com/photo-1587314168485-3236d6710814?auto=format&fit=crop&w=1200&q=80',
                category='Seasonal Special'
            ),
            MenuItem(
                name='Mocha Cloud Affogato',
                description='Premium gelato drowned in a ristretto shot, cacao sparkle, toasted almond flakes.',
                price=490,
                image_url='https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=1200&q=80',
                category='Seasonal Special'
            ),
        ]

        for item in premium_items:
            db.session.add(item)

        db.session.commit()
        print(f"Seeded {len(premium_items)} premium menu items.")

if __name__ == '__main__':
    seed_db()
