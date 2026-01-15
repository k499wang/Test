# Class, and then we can have a set of booked hours
# In order to check for the booked hours, we can check if the current hour is in the set of booked hours


class Booking:
    def __init__(self):
        self._booked_hours = set()

    def book_hour(self, hour):
        if hour in self._booked_hours:
            return False  # Hour already booked
        self._booked_hours.add(hour)
        return True  # Hour successfully booked

    def is_hour_booked(self, hour):
        return hour in self._booked_hours