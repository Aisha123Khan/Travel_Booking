from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, DateField, EmailField, SubmitField
from wtforms.validators import DataRequired, Email
# Login Form
class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


# Register Form
class RegisterForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Register")


# Bus Search Form
class BusSearchForm(FlaskForm):
    source = StringField("Source", validators=[DataRequired()])
    destination = StringField("Destination", validators=[DataRequired()])
    date = DateField("Travel Date", validators=[DataRequired()])
    submit = SubmitField("Search Bus")


# Flight Search Form
class FlightSearchForm(FlaskForm):
    source = StringField("Source", validators=[DataRequired()])
    destination = StringField("Destination", validators=[DataRequired()])
    date = DateField("Travel Date", validators=[DataRequired()])
    submit = SubmitField("Search Flight")


# Hotel Search Form
class HotelSearchForm(FlaskForm):
    city = StringField("City", validators=[DataRequired()])
    submit = SubmitField("Search Hotel")


# Bus Booking Form
class BusBookingForm(FlaskForm):
    name = StringField("Passenger Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired(), Email()])
    phone = StringField("Phone", validators=[DataRequired()])
    submit = SubmitField("Book Bus")


# Flight Booking Form
class FlightBookingForm(FlaskForm):
    name = StringField("Passenger Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired(), Email()])
    phone = StringField("Phone", validators=[DataRequired()])
    submit = SubmitField("Book Flight")


# Hotel Booking Form
class HotelBookingForm(FlaskForm):
    name = StringField("Guest Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired(), Email()])
    phone = StringField("Phone", validators=[DataRequired()])
    check_in = DateField("Check In", validators=[DataRequired()])
    check_out = DateField("Check Out", validators=[DataRequired()])
    submit = SubmitField("Book Hotel")