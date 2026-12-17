
from datetime import datetime
import threading


class Room:

    def __init__(self, room_number, room_type, room_charge):
        self.room_number = room_number
        self.room_type = room_type
        self.__room_charge = room_charge
        self.booking_date = None

    # Getter
    def get_room_charge(self):
        return self.__room_charge

    # Setter
    def set_room_charge(self, charge):
        if charge < 0:
            raise ValueError("Charge cannot be negative")
        self.__room_charge = charge

    # Calculate total bill
    def calculate_total_bill(self, days):
        if days <= 0:
            raise ValueError("Booking days must be greater than zero")

        return self.__room_charge * days

    # Operator Overloading
    def __add__(self, other):
        return self.__room_charge + other.__room_charge

    # Display room details
    def display_details(self):
        print("Room Number:", self.room_number)
        print("Room Type:", self.room_type)
        print("Room Charge:", self.__room_charge)


class Hotel:

    def __init__(self):
        self.reservations = []
        self.lock = threading.Lock()

    # Store reservations
    def add_reservation(self, room, days):

        if days <= 0:
            raise ValueError("Invalid booking days")

        with self.lock:

            for reservation in self.reservations:
                if reservation["room"].room_number == room.room_number:
                    raise ValueError("Room already reserved")

            room.booking_date = datetime.now()

            bill = room.calculate_total_bill(days)

            reservation = {
                "room": room,
                "days": days,
                "bill": bill,
                "date": room.booking_date
            }

            self.reservations.append(reservation)

            print(
                f"Room {room.room_number} reserved successfully!"
            )
            print("Booking Date:", room.booking_date)
            print("Total Bill: Rs.", bill)

    # Display all reservations
    def display_reservations(self):

        with self.lock:

            print("\n----- HOTEL RESERVATIONS -----")

            for reservation in self.reservations:

                room = reservation["room"]

                print("\nRoom Number:", room.room_number)
                print("Room Type:", room.room_type)
                print("Days:", reservation["days"])
                print("Bill: Rs.", reservation["bill"])
                print("Booking Date:", reservation["date"])
