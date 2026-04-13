from datetime import datetime
from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id         = db.Column(db.Integer, primary_key=True)
    username   = db.Column(db.String(80), unique=True, nullable=False)
    email      = db.Column(db.String(120), unique=True, nullable=False)
    password   = db.Column(db.String(256), nullable=False)
    role       = db.Column(db.String(20), default='tourist')
    full_name  = db.Column(db.String(100))
    phone      = db.Column(db.String(20))
    bio        = db.Column(db.Text)
    avatar_url = db.Column(db.String(300))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    bookings = db.relationship('Booking', backref='user', lazy=True)

    def set_password(self, pw):   self.password = generate_password_hash(pw)
    def check_password(self, pw): return check_password_hash(self.password, pw)
    def __repr__(self):           return f'<User {self.username}>'


class Place(db.Model):
    __tablename__ = 'places'
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    category    = db.Column(db.String(50))
    location    = db.Column(db.String(120))
    image_url   = db.Column(db.String(300))
    rating      = db.Column(db.Float, default=4.5)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)


class Accommodation(db.Model):
    __tablename__ = 'accommodations'
    id              = db.Column(db.Integer, primary_key=True)
    name            = db.Column(db.String(120), nullable=False)
    description     = db.Column(db.Text)
    acc_type        = db.Column(db.String(50))
    price_per_night = db.Column(db.Float, nullable=False)
    capacity        = db.Column(db.Integer, default=2)
    location        = db.Column(db.String(120))
    image_url       = db.Column(db.String(300))
    amenities       = db.Column(db.String(300))
    is_verified     = db.Column(db.Boolean, default=False)
    owner_id        = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at      = db.Column(db.DateTime, default=datetime.utcnow)

    bookings = db.relationship('Booking', backref='accommodation', lazy=True)


class Booking(db.Model):
    __tablename__ = 'bookings'
    id               = db.Column(db.Integer, primary_key=True)
    user_id          = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    accommodation_id = db.Column(db.Integer, db.ForeignKey('accommodations.id'), nullable=False)
    check_in         = db.Column(db.Date, nullable=False)
    check_out        = db.Column(db.Date, nullable=False)
    guests           = db.Column(db.Integer, default=1)
    total_price      = db.Column(db.Float)
    payment_method   = db.Column(db.String(50), default='cash')
    payment_status   = db.Column(db.String(30), default='pending')
    status           = db.Column(db.String(30), default='confirmed')
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)


class Experience(db.Model):
    __tablename__ = 'experiences'
    id               = db.Column(db.Integer, primary_key=True)
    name             = db.Column(db.String(120), nullable=False)
    description      = db.Column(db.Text)
    exp_type         = db.Column(db.String(50))
    price            = db.Column(db.Float)
    duration         = db.Column(db.String(50))
    image_url        = db.Column(db.String(300))
    max_participants = db.Column(db.Integer, default=10)
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)


class Product(db.Model):
    __tablename__ = 'products'
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    price       = db.Column(db.Float, nullable=False)
    category    = db.Column(db.String(50))
    image_url   = db.Column(db.String(300))
    seller_id   = db.Column(db.Integer, db.ForeignKey('users.id'))
    stock       = db.Column(db.Integer, default=10)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)
