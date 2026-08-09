from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
class Bus(db.Model):
    __tablename__ = "buses"

    id = db.Column(db.Integer, primary_key=True)
    bus_number = db.Column(db.String(20), unique=True)
    bus_name = db.Column(db.String(100))
    source = db.Column(db.String(100))
    destination = db.Column(db.String(100))
    date = db.Column(db.Date)
    departure_time = db.Column(db.String(20))
    arrival_time = db.Column(db.String(20))
    bus_type = db.Column(db.String(50))
    available_seats = db.Column(db.Integer)
    price = db.Column(db.Float)

class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    passenger_name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    bus_number = db.Column(db.String(20))
    source = db.Column(db.String(100))
    destination = db.Column(db.String(100))
    travel_date = db.Column(db.Date)
    price = db.Column(db.Float)

class Flight(db.Model):
    __tablename__ = "flights"

    id = db.Column(db.Integer, primary_key=True)
    flight_number = db.Column(db.String(20))
    airline = db.Column(db.String(100))
    source = db.Column(db.String(100))
    destination = db.Column(db.String(100))
    date = db.Column(db.Date)
    departure_time = db.Column(db.String(20))
    arrival_time = db.Column(db.String(20))
    available_seats = db.Column(db.Integer)
    price = db.Column(db.Float)

class FlightBooking(db.Model):
    __tablename__ = "flight_bookings"

    id = db.Column(db.Integer, primary_key=True)
    passenger_name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    flight_number = db.Column(db.String(20))
    airline = db.Column(db.String(100))
    source = db.Column(db.String(100))
    destination = db.Column(db.String(100))
    travel_date = db.Column(db.Date)
    price = db.Column(db.Float)

class Hotel(db.Model):
    __tablename__ = "hotels"

    id = db.Column(db.Integer, primary_key=True)
    hotel_name = db.Column(db.String(100))
    city = db.Column(db.String(100))
    room_type = db.Column(db.String(50))
    available_rooms = db.Column(db.Integer)
    price_per_night = db.Column(db.Float)
class HotelBooking(db.Model):
    __tablename__ = "hotel_bookings"

    id = db.Column(db.Integer, primary_key=True)
    guest_name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    hotel_name = db.Column(db.String(100))
    city = db.Column(db.String(100))
    room_type = db.Column(db.String(50))
    check_in = db.Column(db.Date)
    check_out = db.Column(db.Date)
    total_price = db.Column(db.Float)