import pytest
from main import Booking


class TestBooking:
    def test_book_hour_success(self):
        """Test successfully adding regular booking hours."""
        booking = Booking()
        assert booking.book_hour(9) is True
        assert booking.book_hour(10) is True
        assert booking.book_hour(14) is True
        assert booking.is_hour_booked(9) is True
        assert booking.is_hour_booked(10) is True
        assert booking.is_hour_booked(14) is True

    def test_book_hour_already_booked(self):
        """Test booking an hour that is already booked returns False."""
        booking = Booking()
        assert booking.book_hour(9) is True
        assert booking.book_hour(9) is False

    def test_is_hour_booked_when_booked(self):
        """Test is_hour_booked returns True when the hour is booked."""
        booking = Booking()
        booking.book_hour(11)
        assert booking.is_hour_booked(11) is True

    def test_is_hour_booked_when_not_booked(self):
        """Test is_hour_booked returns False when the hour is not booked."""
        booking = Booking()
        assert booking.is_hour_booked(15) is False
