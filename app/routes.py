from flask import render_template, url_for, flash, redirect, request, Blueprint, jsonify
from app import db
from app.models import Product, Category, CartItem, Order, OrderItem, Review, User, WishlistItem, PromoCode
from app.forms import ReviewForm
from flask_login import current_user, login_required
from app.services.product_service import ProductService, OrderService

main = Blueprint('main', __name__)

@main.route("/")
@main.route("/home")
def home():
    categories = Category.query.all()
    featured = ProductService.get_recommendations(user=current_user, limit=4)
    best_sellers = Product.query.offset(4).limit(4).all() 
    products = Product.query.all()
    
    recently_viewed = ProductService.get_recently_viewed(user=current_user, limit=5)
    
    stats = {}
    if current_user.is_authenticated:
        stats = OrderService.get_user_stats(current_user)
        
    return render_template('index.html', 
                           products=products, 
                           categories=categories, 
                           featured=featured, 
                           best_sellers=best_sellers,
                           recently_viewed=recently_viewed,
                           stats=stats)

@main.route("/search")
def search():
    query = request.args.get('q')
    category_id = request.args.get('cat_id', type=int)
    sort_by = request.args.get('sort_by')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    
    if query:
        products = ProductService.search_products(query)
    else:
        products = ProductService.get_all_products(category_id, min_price, max_price, sort_by)
        
    categories = Category.query.all()
    return render_template('index.html', 
                           products=products, 
                           categories=categories, 
                           title=f"Search Results for '{query}'" if query else "Product Listing")

@main.route("/product/<int:product_id>")
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    ProductService.track_recently_viewed(user=current_user, product_id=product.id)
    
    reviews = Review.query.filter_by(product_id=product.id).order_by(Review.date_posted.desc()).all()
    return render_template('product_detail.html', title=product.name, product=product, reviews=reviews)

@main.route("/product/<int:product_id>/review", methods=['POST'])
@login_required
def add_review(product_id):
    product = Product.query.get_or_404(product_id)
    rating = request.form.get('rating', type=int)
    comment = request.form.get('comment')
    
    if rating and comment:
        review = Review(user_id=current_user.id, product_id=product.id, rating=rating, comment=comment)
        db.session.add(review)
        db.session.commit()
        flash('Your review has been posted!', 'success')
    else:
        flash('Please provide both rating and comment.', 'danger')
        
    return redirect(url_for('main.product_detail', product_id=product.id))

@main.route("/cart/add/<int:product_id>")
@login_required
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    cart_item = CartItem.query.filter_by(user_id=current_user.id, product_id=product.id).first()
    if cart_item:
        cart_item.quantity += 1
    else:
        cart_item = CartItem(user_id=current_user.id, product_id=product.id, quantity=1)
        db.session.add(cart_item)
    db.session.commit()
    flash('Item added to cart!', 'success')
    return redirect(url_for('main.cart'))

@main.route("/cart")
@login_required
def cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render_template('cart.html', title='Shopping Cart', cart_items=cart_items, total=total)

@main.route("/cart/remove/<int:item_id>")
@login_required
def remove_from_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.owner != current_user:
        flash('Permission denied.', 'danger')
        return redirect(url_for('main.cart'))
    db.session.delete(cart_item)
    db.session.commit()
    flash('Item removed from cart.', 'success')
    return redirect(url_for('main.cart'))

@main.route("/wishlist")
@login_required
def wishlist():
    items = WishlistItem.query.filter_by(user_id=current_user.id).all()
    return render_template('wishlist.html', title='My Wishlist', items=items)

@main.route("/wishlist/add/<int:product_id>")
@login_required
def add_to_wishlist(product_id):
    product = Product.query.get_or_404(product_id)
    exists = WishlistItem.query.filter_by(user_id=current_user.id, product_id=product.id).first()
    if not exists:
        item = WishlistItem(user_id=current_user.id, product_id=product.id)
        db.session.add(item)
        db.session.commit()
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify({'status': 'success', 'message': f'{product.name} added to wishlist!'})
        flash('Product added to wishlist!', 'success')
    else:
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return jsonify({'status': 'info', 'message': 'Already in wishlist'})
        flash('Product already in wishlist.', 'info')
    return redirect(url_for('main.wishlist'))

@main.route("/wishlist/remove/<int:item_id>")
@login_required
def remove_from_wishlist(item_id):
    item = WishlistItem.query.get_or_404(item_id)
    if item.user_id != current_user.id:
        flash('Permission denied.', 'danger')
        return redirect(url_for('main.home'))
    db.session.delete(item)
    db.session.commit()
    flash('Removed from wishlist.', 'success')
    return redirect(url_for('main.wishlist'))

@main.route("/checkout", methods=['GET', 'POST'])
@login_required
def checkout():
    product_id = request.args.get('product_id', type=int)
    quantity = request.args.get('quantity', 1, type=int)
    promo_code = request.args.get('promo_code')
    use_coins = request.args.get('use_coins', 'false') == 'true'
    
    discount = 0
    if promo_code:
        promo = PromoCode.query.filter_by(code=promo_code, is_active=True).first()
        if promo:
            discount = promo.discount_percentage
    
    if product_id:
        product = Product.query.get_or_404(product_id)
        class MockItem:
            def __init__(self, product, quantity):
                self.product = product
                self.quantity = quantity
        cart_items = [MockItem(product, quantity)]
        subtotal = product.price * quantity
    else:
        cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
        if not cart_items:
            flash('Your cart is empty.', 'info')
            return redirect(url_for('main.home'))
        subtotal = sum(item.product.price * item.quantity for item in cart_items)
    
    total = subtotal * (1 - discount/100)
    
    # Feature 2: SuperCoins Redemption (1 Coin = 1 Rupee)
    coins_discount = 0
    if use_coins:
        coins_discount = min(current_user.supercoins, int(total * 0.1)) # Max 10% redemption
        total -= coins_discount
    
    if request.method == 'POST':
        # 1. Check Stock
        if product_id:
            product = Product.query.get_or_404(product_id)
            if product.stock < quantity:
                flash(f'Sorry, only {product.stock} units of {product.name} are available.', 'danger')
                return redirect(url_for('main.product_detail', product_id=product.id))
        else:
            for item in cart_items:
                if item.product.stock < item.quantity:
                    flash(f'Sorry, only {item.product.stock} units of {item.product.name} are available.', 'danger')
                    return redirect(url_for('main.cart'))

        # 2. Create Order
        order = Order(user_id=current_user.id, total_price=total, status='Confirmed')
        db.session.add(order)
        db.session.flush()
        
        # 3. Update SuperCoins (Earn 1 coin for every 100 spent)
        if use_coins:
            current_user.supercoins -= coins_discount
        
        coins_earned = int(total / 100)
        current_user.supercoins += coins_earned
        
        # 4. Process Items and Update Stock
        if product_id:
            order_item = OrderItem(order_id=order.id, product_id=product.id, quantity=quantity, price=product.price)
            db.session.add(order_item)
            product.stock -= quantity
        else:
            for item in cart_items:
                order_item = OrderItem(order_id=order.id, product_id=item.product.id, quantity=item.quantity, price=item.product.price)
                db.session.add(order_item)
                item.product.stock -= item.quantity
                db.session.delete(item)
        
        db.session.commit()
        flash(f'Order placed! Earned {coins_earned} SuperCoins.', 'success')
        return render_template('order_success.html', order=order)
    
    return render_template('checkout.html', title='Checkout', cart_items=cart_items, subtotal=subtotal, total=total, product_id=product_id, quantity=quantity, discount=discount, promo_code=promo_code, coins_discount=coins_discount, use_coins=use_coins)

@main.route("/apply_promo", methods=['POST'])
@login_required
def apply_promo():
    data = request.get_json()
    code = data.get('code')
    promo = PromoCode.query.filter_by(code=code, is_active=True).first()
    if promo:
        return jsonify({
            'status': 'success', 
            'discount': promo.discount_percentage,
            'message': f'Promo code applied! {promo.discount_percentage}% discount added.'
        })
    return jsonify({'status': 'error', 'message': 'Invalid promo code.'})

@main.route("/update_address", methods=['POST'])
@login_required
def update_address():
    data = request.get_json()
    if not data:
        return jsonify({'status': 'error', 'message': 'No data provided'}), 400
    
    current_user.address_line = data.get('address_line', current_user.address_line)
    current_user.locality = data.get('locality', current_user.locality)
    current_user.pincode = data.get('pincode', current_user.pincode)
    current_user.state = data.get('state', current_user.state)
    current_user.mobile = data.get('mobile', current_user.mobile)
    
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Address updated successfully'})

@main.route("/orders")
@login_required
def order_history():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.date_ordered.desc()).all()
    return render_template('orders.html', title='My Orders', orders=orders)
