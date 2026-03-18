from app.models import Product, Category, Review, Order, RecentlyViewed
from sqlalchemy import or_
from app import db

class ProductService:
    @staticmethod
    def track_recently_viewed(user, product_id):
        if not user or not user.is_authenticated:
            return
        
        # Check if already in recently viewed
        existing = RecentlyViewed.query.filter_by(user_id=user.id, product_id=product_id).first()
        if existing:
            existing.viewed_at = db.func.current_timestamp()
        else:
            new_entry = RecentlyViewed(user_id=user.id, product_id=product_id)
            db.session.add(new_entry)
        
        # Keep only top 10
        count = RecentlyViewed.query.filter_by(user_id=user.id).count()
        if count > 10:
            oldest = RecentlyViewed.query.filter_by(user_id=user.id).order_by(RecentlyViewed.viewed_at.asc()).first()
            db.session.delete(oldest)
            
        db.session.commit()

    @staticmethod
    def get_recently_viewed(user, limit=5):
        if not user or not user.is_authenticated:
            return []
        entries = RecentlyViewed.query.filter_by(user_id=user.id).order_by(RecentlyViewed.viewed_at.desc()).limit(limit).all()
        return [entry.product for entry in entries]

    @staticmethod
    def get_all_products(category_id=None, min_price=None, max_price=None, sort_by=None):
        query = Product.query
        
        if category_id:
            query = query.filter_by(category_id=category_id)
        
        if min_price:
            query = query.filter(Product.price >= min_price)
            
        if max_price:
            query = query.filter(Product.price <= max_price)
            
        if sort_by == 'price_low':
            query = query.order_by(Product.price.asc())
        elif sort_by == 'price_high':
            query = query.order_by(Product.price.desc())
        elif sort_by == 'newest':
            query = query.order_by(Product.id.desc())
            
        return query.all()

    @staticmethod
    def search_products(q):
        if not q:
            return []
        return Product.query.filter(
            or_(
                Product.name.ilike(f'%{q}%'),
                Product.description.ilike(f'%{q}%')
            )
        ).all()

    @staticmethod
    def get_recommendations(user=None, limit=4):
        if user and user.is_authenticated:
            ordered_categories = [item.product.category_id for order in user.orders for item in order.order_items]
            if ordered_categories:
                return Product.query.filter(Product.category_id.in_(ordered_categories)).limit(limit).all()
        
        return Product.query.limit(limit).all()

class OrderService:
    @staticmethod
    def get_user_stats(user):
        orders_count = len(user.orders)
        total_spent = sum(order.total_price for order in user.orders)
        super_coins = int(total_spent / 100) 
        return {
            'orders_count': orders_count,
            'total_spent': total_spent,
            'super_coins': super_coins
        }
