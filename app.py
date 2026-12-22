from flask import Flask, redirect, render_template, request, url_for
import os

from data_utils import analyze_data, get_mock_data, save_data_to_db
from models import Bookmark, Flight, db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///database.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)


def init_db():
    """Create tables and seed sample mock flight records if the database is empty."""
    with app.app_context():
        db.create_all()
        if not Flight.query.first():
            save_data_to_db(get_mock_data())


@app.route("/")
def dashboard():
    origin = (request.args.get("from") or "").strip()
    destination = (request.args.get("to") or "").strip()
    flights = Flight.query.all()
    insights = analyze_data(flights, origin or None, destination or None)
    return render_template(
        "dashboard.html",
        insights=insights,
        origin=origin or None,
        destination=destination or None,
    )


@app.route("/bookmark/<int:flight_id>")
def bookmark(flight_id):
    flight = db.get_or_404(Flight, flight_id)
    new_bookmark = Bookmark(route=flight.route, date=flight.date, price=flight.price)
    db.session.add(new_bookmark)
    db.session.commit()
    return redirect(url_for("admin"))


@app.route("/admin")
def admin():
    bookmarks = Bookmark.query.all()
    return render_template("admin.html", bookmarks=bookmarks)


if __name__ == "__main__":
    init_db()
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug_mode)
