"""This file defines the API routes."""

# pylint: disable = no-name-in-module

from datetime import datetime

from flask import Flask, request, jsonify

from date_functions import (convert_to_datetime, get_day_of_week_on,
                            get_days_between, get_current_age)

app_history = []

app = Flask(__name__)


def add_to_history(current_request):
    """Adds a route to the app history."""
    app_history.append({
        "method": current_request.method,
        "at": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "route": current_request.endpoint
    })


def clear_history():
    """Clears the app history."""
    app_history.clear()


def error_response(message, status_code=400) -> tuple:
    '''
    Helper function for returning an error response
    '''
    return jsonify({"error": message}), status_code


@app.get("/")
def index():
    """Returns an API welcome messsage."""
    return jsonify({"message": "Welcome to the Days API."})


@app.post("/between")
def between():
    '''
    Return number of days between two dates and 
    rejects invalid formats
    '''
    add_to_history(request)

    data = request.get_json()
    if not isinstance(data, dict) or "first" not in data or "last" not in data:
        return error_response("Missing required data.")

    try:
        first = convert_to_datetime(data["first"])
        last = convert_to_datetime(data["last"])
    except (ValueError, TypeError):
        return error_response("Unable to convert value to datetime.")

    return jsonify({"days": get_days_between(first, last)})


@app.post("/weekday")
def weekday():
    '''
    Returns day of the week for a date
    '''
    add_to_history(request)

    data = request.get_json()
    if not isinstance(data, dict) or "date" not in data:
        return error_response("Missing required data.")

    try:
        date_val = convert_to_datetime(data["date"])
    except ValueError:
        return error_response("Unable to convert value to datetime.")

    return jsonify({"weekday": get_day_of_week_on(date_val)})


@app.route("/history", methods=["GET", "DELETE"])
def history():
    '''
    Clears history or return recent history
    '''
    add_to_history(request)

    if request.method == "DELETE":
        clear_history()
        return jsonify({"status": "History cleared"})

    try:
        number = int(request.args.get("number", 5))
    except ValueError:
        number = 0

    if not 1 <= number <= 20:
        return error_response("Number must be an integer between 1 and 20.")
    return app_history[-number:][::-1]


@app.get("/current_age")
def current_age():
    '''
    Return age given a birthday
    '''
    add_to_history(request)

    date = request.args.get("date")

    if date is None:
        return error_response("Date parameter is required.")

    try:
        birthdate = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        return error_response("Value for date parameter is invalid.")

    return jsonify({"current_age": get_current_age(birthdate)})


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(port=8080, debug=True)
