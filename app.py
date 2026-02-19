from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ark_development.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    nationality = db.Column(db.String(50), nullable=False)  # Egyptian or Non-Egyptian
    full_name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    tickets = db.relationship('Ticket', backref='buyer', lazy=True)

class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    ticket_type = db.Column(db.String(50), nullable=False)  # Conference
    price = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), nullable=False)  # USD or EGP
    purchase_date = db.Column(db.DateTime, default=datetime.utcnow)
    ticket_number = db.Column(db.String(50), unique=True)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    """Main page with pyramids"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        full_name = request.form.get('full_name')
        nationality = request.form.get('nationality')

        if not all([username, email, password, confirm_password, full_name, nationality]):
            flash('All fields are required!', 'error')
            return redirect(url_for('register'))

        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('register'))

        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Email already exists!', 'error')
            return redirect(url_for('register'))

        user = User(
            username=username,
            email=email,
            password=generate_password_hash(password),
            full_name=full_name,
            nationality=nationality
        )

        db.session.add(user)
        db.session.commit()

        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            flash(f'Welcome, {user.full_name}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password!', 'error')

    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard showing Egyptian city"""
    user_tickets = Ticket.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', tickets=user_tickets)

@app.route('/buy-ticket', methods=['GET', 'POST'])
@login_required
def buy_ticket():
    """Ticket purchasing page"""
    if request.method == 'POST':
        # Determine price based on nationality
        if current_user.nationality.lower() == 'egyptian':
            price = 1150
            currency = 'EGP'
        else:
            price = 25
            currency = 'USD'

        # Generate ticket number
        ticket_number = f"ARK-{current_user.id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"

        ticket = Ticket(
            user_id=current_user.id,
            ticket_type='Conference',
            price=price,
            currency=currency,
            ticket_number=ticket_number
        )

        db.session.add(ticket)
        db.session.commit()

        flash(f'Ticket purchased successfully! Ticket #: {ticket_number}', 'success')
        return redirect(url_for('dashboard'))

    # Display price based on nationality
    if current_user.nationality.lower() == 'egyptian':
        ticket_price = "1150 EGP"
    else:
        ticket_price = "$25 USD"

    return render_template('buy_ticket.html', ticket_price=ticket_price)

@app.route('/logout')
@login_required
def logout():
    """Logout route"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
