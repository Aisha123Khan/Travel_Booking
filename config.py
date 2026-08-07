class Config:
    SECRET_KEY = "travel-booking-secret"

    SQLALCHEMY_DATABASE_URI = "sqlite:///travel.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False