from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "eventbooking123"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bookings.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# -----------------------------
# Models
# -----------------------------

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    category = db.Column(db.String(100))
    price = db.Column(db.Integer)
    total_seats = db.Column(db.Integer)
    available_seats = db.Column(db.Integer)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    
class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    event = db.Column(db.String(100))
    seats = db.Column(db.Integer)

# -----------------------------
# Login
# -----------------------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(
            username=username,
            password=password
        ).first()

        if user:
            session['user'] = username
            return redirect('/')

        return "Invalid Username or Password"

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        existing_user = User.query.filter_by(
            username=username
        ).first()

        if existing_user:
            return "Username already exists"

        user = User(
            username=username,
            password=password
        )

        db.session.add(user)
        db.session.commit()

        return redirect('/login')

    return render_template('register.html')

# -----------------------------
# Home
# -----------------------------

@app.route('/')
def home():

    if 'user' not in session:
        return redirect('/login')

    events = Event.query.all()

    return render_template(
        'index.html',
        events=events
    )

# -----------------------------
# Event Details
# -----------------------------

@app.route('/event/<int:id>')
def event(id):

    if 'user' not in session:
        return redirect('/login')

    event = Event.query.get_or_404(id)

    return render_template(
        'event.html',
        event=event
    )

# -----------------------------
# Book Ticket
# -----------------------------

@app.route('/book', methods=['POST'])
def book():

    event_name = request.form['event']
    seats = int(request.form['seats'])

    event = Event.query.filter_by(
        name=event_name
    ).first()

    if seats > event.available_seats:
        return f"Only {event.available_seats} seats available"

    booking = Booking(
        name=request.form['name'],
        email=request.form['email'],
        event=event_name,
        seats=seats
    )

    event.available_seats -= seats

    db.session.add(booking)
    db.session.commit()

    return redirect('/dashboard')

# -----------------------------
# Dashboard
# -----------------------------

@app.route('/dashboard')
def dashboard():

    if 'user' not in session:
        return redirect('/login')

    bookings = Booking.query.all()

    total_bookings = len(bookings)

    total_tickets = sum(b.seats for b in bookings)

    return render_template(
        'dashboard.html',
        bookings=bookings,
        total_bookings=total_bookings,
        total_tickets=total_tickets
    )

# -----------------------------
# Database Setup
# -----------------------------

if __name__ == '__main__':

    with app.app_context():

        db.create_all()

        if Event.query.count() == 0:

            db.session.add(
                Event(
                    name="Music Festival",
                    category="Music",
                    price=500,
                    total_seats=100,
                    available_seats=100
                )
            )

            db.session.add(
                Event(
                    name="Tech Conference",
                    category="Technology",
                    price=1000,
                    total_seats=80,
                    available_seats=80
                )
            )

            db.session.add(
                Event(
                    name="Startup Meetup",
                    category="Business",
                    price=700,
                    total_seats=50,
                    available_seats=50
                )
            )

            db.session.commit()

    app.run(debug=True)