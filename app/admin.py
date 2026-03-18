from flask import render_template, url_for, flash, redirect, request, Blueprint
from app import db
from app.models import Product, Category, User, Order
from app.forms import ProductForm
from flask_login import current_user, login_required
from functools import wraps

admin = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Admin access required.', 'danger')
            return redirect(url_for('main.home'))
        return f(*args, **kwargs)
    return decorated_function

@admin.route("/dashboard")
@login_required
@admin_required
def dashboard():
    products_count = Product.query.count()
    users_count = User.query.count()
    orders_count = Order.query.count()
    return render_template('admin/dashboard.html', title='Admin Dashboard', products_count=products_count, users_count=users_count, orders_count=orders_count)

@admin.route("/products")
@login_required
@admin_required
def manage_products():
    products = Product.query.all()
    return render_template('admin/products.html', title='Manage Products', products=products)

@admin.route("/product/new", methods=['GET', 'POST'])
@login_required
@admin_required
def add_product():
    form = ProductForm()
    form.category_id.choices = [(c.id, c.name) for c in Category.query.all()]
    if form.validate_on_submit():
        product = Product(name=form.name.data, description=form.description.data, price=form.price.data, stock=form.stock.data, category_id=form.category_id.data)
        db.session.add(product)
        db.session.commit()
        flash('Product added successfully!', 'success')
        return redirect(url_for('admin.manage_products'))
    return render_template('admin/product_form.html', title='Add Product', form=form)

@admin.route("/category/new", methods=['GET', 'POST'])
@login_required
@admin_required
def add_category():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        if name:
            category = Category(name=name, description=description)
            db.session.add(category)
            db.session.commit()
            flash('Category added!', 'success')
            return redirect(url_for('admin.dashboard'))
    return render_template('admin/category_form.html', title='Add Category')
