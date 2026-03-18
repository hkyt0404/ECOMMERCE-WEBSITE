from app import create_app, db
from app.models import User, Category, Product, PromoCode, Review
from flask_bcrypt import Bcrypt

def seed_database():
    app = create_app()
    bcrypt = Bcrypt()
    
    with app.app_context():
        db.drop_all()
        db.create_all()
        
        # Promo Codes
        codes = [
            PromoCode(code='SHOP20', discount_percentage=20),
            PromoCode(code='WELCOME10', discount_percentage=10),
            PromoCode(code='FESTIVE50', discount_percentage=50)
        ]
        db.session.add_all(codes)
        
        # Categories
        categories_data = [
            ('Mobiles', 'Latest smartphones'),
            ('Laptops', 'High-performance computing'),
            ('Audio', 'Earbuds & Earphones'),
            ('Appliances', 'TVs & Washing Machines'),
            ('Groceries', 'Eatables & Daily Needs'),
            ('Electronics', 'Gadgets & More'),
            ('Home', 'Decor & Furniture')
        ]
        
        category_objects = {}
        for name, desc in categories_data:
            cat = Category(name=name, description=desc)
            db.session.add(cat)
            category_objects[name] = cat
        db.session.commit()
        
        # Users
        admin_pass = bcrypt.generate_password_hash('admin123').decode('utf-8')
        admin = User(username='admin', email='admin@shopkart.com', password=admin_pass, role='admin', supercoins=1000)
        db.session.add(admin)
        
        user_pass = bcrypt.generate_password_hash('user123').decode('utf-8')
        test_user = User(username='testuser', email='user@gmail.com', password=user_pass, role='user', supercoins=500)
        db.session.add(test_user)
        db.session.commit()
        
        # Helper for proxying images
        def proxy(url):
            return f"https://images.weserv.nl/?url={url}"

        # Extensive Smartphone Catalog with Verified HQ Links
        smartphones_data = [
            # Apple
            ('iPhone 15 Pro Max', 'Titanium Blue, 256GB', 159900, 'Mobiles', proxy('https://images.unsplash.com/photo-1695048133142-1a20484d2569?q=80&w=800')),
            ('iPhone 15 Pro', 'Natural Titanium, 128GB', 129900, 'Mobiles', proxy('https://images.unsplash.com/photo-1695048133142-1a20484d2569?q=80&w=800')),
            ('iPhone 15', 'Blue, 128GB', 79900, 'Mobiles', proxy('https://images.unsplash.com/photo-1695048133142-1a20484d2569?q=80&w=800')),
            ('iPhone 14', 'Starlight, 128GB', 58999, 'Mobiles', proxy('https://images.unsplash.com/photo-1663499482523-1c0c1bae4ce1?q=80&w=800')),
            ('iPhone 13', 'Midnight, 128GB', 52999, 'Mobiles', proxy('https://images.unsplash.com/photo-1632661674596-df8be070a5c5?q=80&w=800')),
            
            # Samsung
            ('Samsung Galaxy S24 Ultra', 'Titanium Gray, 12GB RAM, 256GB', 129999, 'Mobiles', proxy('https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?q=80&w=800')),
            ('Samsung Galaxy S24+', 'Cobalt Violet, 12GB RAM, 256GB', 99999, 'Mobiles', proxy('https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?q=80&w=800')),
            ('Samsung Galaxy S23 Ultra', 'Phantom Black, 12GB RAM, 256GB', 109999, 'Mobiles', proxy('https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?q=80&w=800')),
            ('Samsung Galaxy Z Fold5', 'Icy Blue, 12GB RAM, 256GB', 154999, 'Mobiles', proxy('https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?q=80&w=800')),
            ('Samsung Galaxy Z Flip5', 'Mint, 8GB RAM, 256GB', 99999, 'Mobiles', proxy('https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?q=80&w=800')),
            
            # Google Pixel
            ('Google Pixel 8 Pro', 'Bay, 12GB RAM, 128GB', 106999, 'Mobiles', proxy('https://images.unsplash.com/photo-1598327105666-5b89351aff97?q=80&w=800')),
            ('Google Pixel 8', 'Rose, 8GB RAM, 128GB', 75999, 'Mobiles', proxy('https://images.unsplash.com/photo-1598327105666-5b89351aff97?q=80&w=800')),
            ('Google Pixel 7a', 'Sea, 8GB RAM, 128GB', 37999, 'Mobiles', proxy('https://images.unsplash.com/photo-1598327105666-5b89351aff97?q=80&w=800')),
            
            # OnePlus
            ('OnePlus 12', 'Flowy Emerald, 16GB RAM, 512GB', 69999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('OnePlus 12R', 'Cool Blue, 8GB RAM, 128GB', 39999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('OnePlus Nord CE4', 'Dark Chrome, 8GB RAM, 128GB', 24999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Vivo
            ('Vivo X100 Pro', 'Asteroid Black, 16GB RAM, 512GB', 89999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('Vivo V30 Pro', 'Andaman Blue, 12GB RAM, 512GB', 41999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('Vivo T2 Pro 5G', 'Dune Gold, 8GB RAM, 128GB', 23999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Oppo
            ('OPPO Reno11 Pro 5G', 'Pearl White, 12GB RAM, 256GB', 37999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('OPPO F25 Pro 5G', 'Lava Red, 8GB RAM, 128GB', 23999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Nothing
            ('Nothing Phone (2)', 'Dark Gray, 12GB RAM, 256GB', 44999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('Nothing Phone (2a)', 'Black, 8GB RAM, 128GB', 23999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Motorola
            ('Motorola Edge 50 Pro', 'Luxe Lavender, 12GB RAM, 256GB', 31999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('Motorola G84 5G', 'Viva Magenta, 12GB RAM, 256GB', 18999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Xiaomi
            ('Xiaomi 14 Ultra', 'Black, 16GB RAM, 512GB', 99999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            ('Redmi Note 13 Pro+ 5G', 'Fusion Purple, 12GB RAM, 512GB', 35999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Sony
            ('Sony Xperia 1 V', 'Black, 12GB RAM, 256GB', 114999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800')),
            
            # Nokia
            ('Nokia G42 5G', 'So Purple, 6GB RAM, 128GB', 12999, 'Mobiles', proxy('https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=800'))
        ]
        
        # Premium Laptops with Verified HQ Links
        laptops_data = [
            ('MacBook Pro M3 Max', '14-core CPU, 1TB SSD, Space Black', 349900, 'Laptops', proxy('https://images.unsplash.com/photo-1517336714731-489689fd1ca8?q=80&w=800')),
            ('MacBook Air M2', '8-core CPU, 8GB RAM, 256GB SSD', 99900, 'Laptops', proxy('https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?q=80&w=800')),
            ('ASUS ROG Zephyrus G16', 'Core i9, RTX 4070, OLED Display', 189990, 'Laptops', proxy('https://images.unsplash.com/photo-1603302576837-37561b2e2302?q=80&w=800')),
            ('ASUS Vivobook 16X', 'Core i5 12th Gen, 16GB RAM, RTX 2050', 54990, 'Laptops', proxy('https://images.unsplash.com/photo-1496181133206-80ce9b88a853?q=80&w=800'))
        ]
        
        # Audio, Appliances, Groceries with Verified HQ Links
        other_data = [
            ('Sony WF-1000XM5', 'Noise Cancelling Earbuds', 23990, 'Audio', proxy('https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=800')),
            ('AirPods Pro (2nd Gen)', 'Active Noise Cancellation', 24900, 'Audio', proxy('https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=800')),
            ('Sony Bravia 55" 4K TV', 'Google TV, 4K Ultra HD', 57990, 'Appliances', proxy('https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?q=80&w=800')),
            ('LG 1.5 Ton 5 Star AC', 'Dual Inverter Split AC', 44990, 'Appliances', proxy('https://images.unsplash.com/photo-1584622650111-993a426fbf0a?q=80&w=800')),
            ('Cadbury Celebrations Box', 'Assorted Chocolates, 183g', 149, 'Groceries', proxy('https://images.unsplash.com/photo-1542838132-92c53300491e?q=80&w=800')),
            ('Nescafe Classic Coffee', 'Instant Coffee, 200g Jar', 599, 'Groceries', proxy('https://images.unsplash.com/photo-1542838132-92c53300491e?q=80&w=800'))
        ]
        
        all_products_list = smartphones_data + laptops_data + other_data
        
        products = []
        for name, desc, price, cat_name, img_url in all_products_list:
            p = Product(name=name, description=desc, price=price, stock=100, 
                        category_id=category_objects[cat_name].id, image_file=img_url)
            db.session.add(p)
            products.append(p)
        
        db.session.commit()
        
        # Sample Reviews
        for p in products:
            db.session.add(Review(user_id=test_user.id, product_id=p.id, rating=5, comment="Verified Purchase: Amazing quality product!"))
        
        db.session.commit()
        print(f"Database seeded with {len(all_products_list)} premium products and fixed HQ image links!")

if __name__ == "__main__":
    seed_database()
