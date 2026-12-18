"""Functions for working with dates."""

from datetime import datetime, date


def convert_to_datetime(date_val: str) -> datetime:
    '''
    Converts a string to a date time object and 
    raises error when not possible
    '''
    try:
        return datetime.strptime(date_val, "%d.%m.%Y")
    except ValueError:
        raise ValueError("Unable to convert value to datetime.")


def get_days_between(first: datetime, last: datetime) -> int:
    '''
    Calculates number of days between two dates and 
    raises error when dates are not of correct type
    '''
    if not isinstance(first, datetime) or not isinstance(last, datetime):
        raise TypeError("Datetimes required.")
    return (last - first).days


def get_day_of_week_on(date_val: datetime) -> str:
    '''
    Finds day of the week given a date and raises error 
    when date is of the incorrect type
    '''
    if not isinstance(date_val, datetime):
        raise TypeError("Datetime required.")
    return date_val.strftime("%A")


def get_current_age(birthdate: date) -> int:
    '''
    Calculates age and accounts for whether user has had their birthday 
    yet and raises error for invalid  birthdate type 
    '''
    present_date = datetime.today()
    if not isinstance(birthdate, date):
        raise TypeError("Date required.")
    age = present_date.year - birthdate.year
    if (present_date.month, present_date.day) < (birthdate.month, birthdate.day):
        age -= 1
    return age
