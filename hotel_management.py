
from datetime import date, datetime
import threading


# Q1: Class and Constructor
class Room:

    def __init__(self, r_no, r_type, r_charges):

        self.r_no = r_no
        self.r_type = r_type
        self.__r_charges = r_charges
        self.booking_date = date.today()
        self.booking_time = datetime.now()

    # Q3: Getter
    def get_charges(self):
        return self.__r_charges

    # Q3: Setter
    def set_charges(self, amt):

        if amt < 0:
            raise ValueError("Charges cannot be negative")

        self.__r_charges = amt

    # Q4: Calculate Total Bill
    def total(self, days):

        if days <= 0:
            raise ValueError("Days must be greater than zero")

        result = self.__r_charges * days

        print("\n----- ROOM BILL -----")
        print("Room No:", self.r_no)
        print("Room Type:", self.r_type)
        print("Room Charges:", self.__r_charges)
        print("Booking Days:", days)
        print("Total Bill:", result)

        return result

    # Q9: Operator Overloading
    def __add__(self, other):

        if not isinstance(other, Room):
            return NotImplemented

        return self.__r_charges + other.__r_charges

    # Q2: Display Room Details
    def details(self):

        print("Room No:", self.r_no)
        print("Room Type:", self.r_type)
        print("Room Charges:", self.__r_charges)
        print("Booking Date:", self.booking_date)
        print("Booking Time:", self.booking_time)


# Q5: Container Class
class Hotel:

    def __init__(self):

        self.reserve = []
        self.lock = threading.Lock()

    def adding(self, room):

        with self.lock:

            for i in self.reserve:

                if i.r_no == room.r_no:
                    raise ValueError("Room already exists")

            self.reserve.append(room)

    def details(self):

        with self.lock:

            print("\n----- HOTEL ROOM DETAILS -----")

            for i in self.reserve:

                i.details()
                print("------------------------")


# Q10: Multithreading Function
def add_room(hotel, room):

    try:

        hotel.adding(room)

        print("Room", room.r_no, "added successfully!")

    except ValueError as e:

        print("Error:", e)


# MAIN PROGRAM

# Creating Room Objects

obj1 = Room(101, "Luxury", 500)
obj2 = Room(102, "Basic", 100)
obj3 = Room(103, "Luxury", 500)
obj4 = Room(104, "Luxury", 500)
obj5 = Room(105, "Basic", 100)


# Q2: Display Room Details

print("\n----- ROOM DETAILS -----")

obj1.details()


# Q3: Getter and Setter

print("\n----- GETTER AND SETTER -----")

print("Old Charges:", obj1.get_charges())

obj1.set_charges(1200)

print("Updated Charges:", obj1.get_charges())


# Q4: Total Bill

print("\n----- TOTAL BILL -----")

try:

    days = int(input("Enter Booking Days: "))

    obj1.total(days)

except ValueError as e:

    print("Error:", e)


# Q5: Create Hotel Object

hotel = Hotel()


# Q6: Exception Handling

print("\n----- EXCEPTION HANDLING -----")

try:

    obj1.set_charges(-500)

except ValueError as e:

    print("Error:", e)


# Q7: Date and Time

print("\n----- DATE AND TIME -----")

print("Current Date:", date.today())
print("Current Time:", datetime.now().time())


# Q8: Module Import

print("\n----- MODULE -----")

print("Built-in datetime and threading modules imported successfully!")


# Q9: Operator Overloading

print("\n----- OPERATOR OVERLOADING -----")

total_charges = obj1 + obj2

print("Combined Room Charges:", total_charges)


# Q10: Multithreading

print("\n----- MULTITHREADING -----")

threads = []

rooms = [obj1, obj2, obj3, obj4, obj5]

for room in rooms:

    t = threading.Thread(
        target=add_room,
        args=(hotel, room)
    )

    threads.append(t)

    t.start()


for t in threads:

    t.join()


# Display All Rooms

hotel.details()

print("\nHotel Management System Completed!")
