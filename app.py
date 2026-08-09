from datetime import date, datetime

from flask import Flask, render_template, request, session, redirect, url_for
from config import Config
from models import User, db, Bus, Flight, FlightBooking, Hotel, HotelBooking,Booking
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.config.from_object(Config)
app.config["SECRET_KEY"] = "YOUR_GENERATED_SECRET_KEY"

db.init_app(app)

with app.app_context():
    db.create_all()
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])

        user = User(
            name=name,
            email=email,
            password=password
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            session["user_id"] = user.id

            return redirect(url_for("home"))

        return "Invalid Email or Password"

    return render_template("login.html")
@app.route("/profile")
def profile():

    if "user_id" not in session:
        return redirect(url_for("login"))

    user = User.query.get(session["user_id"])

    return render_template(
        "profile.html",
        user=user
    )
@app.route("/bus", methods=["GET", "POST"])
def bus():

    buses = []

    if request.method == "POST":

        source = request.form["source"].strip()
        destination = request.form["destination"].strip()
        date = datetime.strptime(
        request.form["date"],
        "%Y-%m-%d"
        ).date()

        # Debug prints
        print("Source:", source)
        print("Destination:", destination)
        print("Date:", date)

        buses = Bus.query.filter_by(
            source=source,
            destination=destination,
            date=date
        ).all()

        print("Total buses found:", len(buses))
        print("Source:", source)
        print("Destination:", destination)
        print("Date:", date)

        return render_template(
            "bus.html",
            buses=buses,
            searched=True
        )

    return render_template(
        "bus.html",
        buses=[],
        searched=False
    )


@app.route("/add_sample_buses")
def add_sample_buses():

    if Bus.query.first():
        return "Sample buses already added!"

    buses = [

        Bus(
            bus_number="BUS101",
            bus_name="Volvo AC",
            source="Delhi",
            destination="Jaipur",
            date=datetime.strptime("2026-08-10", "%Y-%m-%d").date(),
            departure_time="08:00 AM",
            arrival_time="01:00 PM",
            bus_type="AC Sleeper",
            available_seats=30,
            price=850
        ),

        Bus(
            bus_number="BUS102",
            bus_name="Red Express",
            source="Delhi",
            destination="Jaipur",
            date=datetime.strptime("2026-08-10", "%Y-%m-%d").date(),
            departure_time="10:00 AM",
            arrival_time="03:00 PM",
            bus_type="AC Seater",
            available_seats=25,
            price=700
        ),

        Bus(
            bus_number="BUS103",
            bus_name="Royal Travels",
            source="Delhi",
            destination="Agra",
            date=datetime.strptime("2026-08-10", "%Y-%m-%d").date(),
            departure_time="07:00 AM",
            arrival_time="11:00 AM",
            bus_type="Sleeper",
            available_seats=20,
            price=600
        )

    ]

    db.session.add_all(buses)
    db.session.commit()

    return "Sample buses added successfully!"
@app.route("/book/<int:bus_id>", methods=["GET", "POST"])
def book(bus_id):

    bus = Bus.query.get_or_404(bus_id)

    if request.method == "POST":

        booking = Booking(
            passenger_name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            bus_number=bus.bus_number,
            source=bus.source,
            destination=bus.destination,
            travel_date=bus.date,
            price=bus.price
        )

        db.session.add(booking)
        db.session.commit()

        return render_template(
            "confirmation.html",
            booking=booking
        )

    return render_template(
        "book_bus.html",
        bus=bus
    )

@app.route("/flight", methods=["GET", "POST"])
def flight():
    flights = []
    if request.method == "POST":
        source = request.form["source"]
        destination = request.form["destination"]
        date = datetime.strptime(
            request.form["date"],
            "%Y-%m-%d"
        ).date()
        print(source)
        print(destination)
        print(date)
        flights = Flight.query.filter_by(
            source=source,
            destination=destination,
            date=date
        ).all()
        
        print(flights)
        return render_template(
            "flight.html",
            flights=flights,
            searched=True
        )

    return render_template(
        "flight.html",
        searched=False
)


@app.route("/add_sample_flights")
def add_sample_flights():
    if Flight.query.first():
        return "Flights already added!"
    flights = [
        Flight(
            flight_number="AI101",
            airline="Air India",
            source="Delhi",
            destination="Mumbai",
            date=datetime.strptime("2026-08-10", "%Y-%m-%d").date(),
            departure_time="09:00 AM",
            arrival_time="11:15 AM",
            available_seats=45,
            price=4500
        ),

        Flight(
            flight_number="6E221",
            airline="IndiGo",
            source="Delhi",
            destination="Mumbai",
            date=datetime.strptime("2026-08-10", "%Y-%m-%d").date(),
            departure_time="01:30 PM",
            arrival_time="03:45 PM",
            available_seats=30,
            price=3900
        ),

        Flight(
            flight_number="SG110",
            airline="SpiceJet",
            source="Delhi",
            destination="Bangalore",
            date=datetime.strptime("2026-08-10", "%Y-%m-%d").date(),
            departure_time="06:30 PM",
            arrival_time="09:10 PM",
            available_seats=20,
            price=5200
        )
    ]

    db.session.add_all(flights)
    db.session.commit()

    return "Flights Added!"

@app.route("/book_flight/<int:flight_id>", methods=["GET", "POST"])
def book_flight(flight_id):

    flight = Flight.query.get_or_404(flight_id)

    if request.method == "POST":

        booking = FlightBooking(
            passenger_name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            flight_number=flight.flight_number,
            airline=flight.airline,
            source=flight.source,
            destination=flight.destination,
            travel_date=flight.date,
            price=flight.price
        )

        db.session.add(booking)
        db.session.commit()

        return render_template(
            "flight_confirmation.html",
            booking=booking
        )

    return render_template(
        "book_flight.html",
        flight=flight
    )
@app.route("/add_sample_hotels")
def add_sample_hotels():

    if Hotel.query.first():
        return "Hotels already added!"

    hotels = [

        Hotel(
            hotel_name="Taj Palace",
            city="Delhi",
            room_type="Deluxe",
            available_rooms=20,
            price_per_night=4500
        ),

        Hotel(
            hotel_name="The Oberoi",
            city="Mumbai",
            room_type="Suite",
            available_rooms=10,
            price_per_night=7000
        ),

        Hotel(
            hotel_name="ITC Gardenia",
            city="Bangalore",
            room_type="Standard",
            available_rooms=15,
            price_per_night=3500
        )
    ]
    db.session.add_all(hotels)
    db.session.commit()
    return "Hotels Added!"
@app.route("/hotel", methods=["GET", "POST"])
def hotel():

    hotels = []

    if request.method == "POST":

        city = request.form["city"]

        print(city)   # Debug

        hotels = Hotel.query.filter_by(city=city).all()

        print(hotels)   # Debug

        return render_template(
            "hotel.html",
            hotels=hotels,
            searched=True
        )

    return render_template(
        "hotel.html",
        hotels=[],
        searched=False
    )

@app.route("/book_hotel/<int:hotel_id>", methods=["GET", "POST"])
def book_hotel(hotel_id):

    hotel = Hotel.query.get_or_404(hotel_id)

    if request.method == "POST":

        check_in = datetime.strptime(
            request.form["check_in"],
            "%Y-%m-%d"
        ).date()

        check_out = datetime.strptime(
            request.form["check_out"],
            "%Y-%m-%d"
        ).date()

        nights = max((check_out - check_in).days, 1)

        total_price = nights * hotel.price_per_night

        booking = HotelBooking(
            guest_name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            hotel_name=hotel.hotel_name,
            city=hotel.city,
            room_type=hotel.room_type,
            check_in=check_in,
            check_out=check_out,
            total_price=total_price
        )

        db.session.add(booking)
        db.session.commit()

        return render_template(
            "hotel_confirmation.html",
            booking=booking
        )

    return render_template(
        "book_hotel.html",
        hotel=hotel
    )

@app.route("/check_buses")
def check_buses():

    buses = Bus.query.all()

    return {
        "total_buses": len(buses),
        "data": [
            {
                "id": bus.id,
                "bus_number": bus.bus_number,
                "source": bus.source,
                "destination": bus.destination,
                "date": str(bus.date)
            }
            for bus in buses
        ]
    }
if __name__ == "__main__":
    app.run(debug=True)