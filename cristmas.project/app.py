from flask import Flask, render_template, session, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.secret_key = 'christmas_2025_no_translate'


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///christmas_shop.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
with app.app_context():
    db.create_all()




class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    product_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Integer, nullable=False)



class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False) 
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)


with app.app_context():
    db.drop_all()  
    db.create_all() 
    print("ბაზა წარმატებით განახლდა!")

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        u_name = request.form.get('username')
        u_email = request.form.get('email')
        u_pass = request.form.get('password')

        existing_user = User.query.filter_by(email=u_email).first()
        if existing_user:
            return "ეს მეილი უკვე დარეგისტრირებულია! სცადეთ ლოგინი."
            

        new_user = User(username=u_name, email=u_email, password=u_pass)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # ლოგინის ლოგიკა (მონაცემების შემოწმება)
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        if user and user.password == password:
            session['user_id'] = user.id
            session['user_name'] = user.username
            return redirect(url_for('index'))
            
    return render_template('register.html') # ლოგინის დროსაც იგივე ფაილს ვხსნით

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('register'))
    
    user_cart = Cart.query.filter_by(user_id=session['user_id']).all()
    total_price = sum(item.price for item in user_cart)
    return render_template('index.html', cart=user_cart, total=total_price, name=session.get('user_name'))

@app.route('/category/<type>')
def category(type):
    if 'user_id' not in session:
        return redirect(url_for('register'))
    
    products = [] 
    if type == 'trees':
        products = [
            {'name': 'Classic Green', 'price': 150, 'img': 'tree1.jpg'},
            {'name': 'White Frost', 'price': 220, 'img': 'tree2.jpg'},
            {'name': 'White Frzst', 'price': 320, 'img': 'tree2.jpzg'}
        ]
    else:
        products = [{'name': 'LED Lights', 'price': 35, 'img': 'Led_light.jfif'},
                    {'name': 'Golden ornament set', 'price': 25, 'img': 'decor2.jpg'},
                    {'name': 'Reindeer Table Figurine', 'price': 65, 'img': 'decor2.jpg'}
                    
                    
                    
                    ]

    return render_template(f'{type}.html', 
                           products=products, 
                           name=session.get('user_name'),
                           txt={})

    if sort_order == 'asc':
        products = sorted(products, key=lambda x: x['price'])
    elif sort_order == 'desc':
        products = sorted(products, key=lambda x: x['price'], reverse=True)

    return render_template(f'{type}.html', products=products, name=session.get('user_name'))

@app.route('/add_to_cart/<name>/<int:price>')
def add_to_cart(name, price):
    if 'user_id' not in session:
        return redirect(url_for('register'))
    
    new_item = Cart(user_id=session['user_id'], product_name=name, price=price)
    db.session.add(new_item)
    db.session.commit()
    return redirect(request.referrer or url_for('index'))


 
@app.route('/clear_cart')
def clear_cart():
    if 'user_id' in session:
        Cart.query.filter_by(user_id=session['user_id']).delete()
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('register'))

@app.route('/')
def text():
    if 'user_id' not in session:
        return redirect(url_for('register'))
    
    user_cart = Cart.query.filter_by(user_id=session['user_id']).all()
    total_price = sum(item.price for item in user_cart)
    
    return render_template('index.html', 
                           cart=user_cart, 
                           total=total_price, 
                           name=session.get('user_name'),
                           txt={})


@app.route('/checkout')
def checkout_page():
    if 'user_id' not in session:
        return redirect(url_for('register'))
    
    return render_template('check_out.html', name=session.get('user_name'), txt={})

@app.route('/contact')
def contact():
    return render_template('contact.html', name=session.get('user_name'), txt={})

@app.route('/about')
def about():
    return render_template('about.html', name=session.get('user_name'), txt={})

@app.route('/checkout')
def checkout():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_cart = Cart.query.filter_by(user_id=session['user_id']).all()
    
    total_price = sum(float(item.price) for item in user_cart)
    
    return render_template('check_out.html', 
                           total=total_price, 
                           name=session.get('user_name'),
                           txt={})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)