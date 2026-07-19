from room import Room
from hotel import Hotel

hotel = Hotel()

while True:
    print("\n===== HOTEL BOOKING SYSTEM =====")
    print("1. Add Room")
    print("2. Display Rooms")
    print("3. Book Room")
    print("4. Cancel Booking")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        room_num = int(input("Enter room number: "))
        room_type = input("Enter room type: ")
        price = int(input("Enter room price: "))

        room = Room(room_num, room_type, price)
        hotel.add_room(room)

    elif choice == "2":
        hotel.display_room()

    elif choice == "3":
        room_num = int(input("Enter room number to book: "))
        hotel.book_room(room_num)

    elif choice == "4":
        room_num = int(input("Enter room number to cancel booking: "))
        hotel.cancel_booking(room_num)

    elif choice == "5":
        print("Thank you for using Hotel Booking System!")
        break

    else:
        print("Invalid choice.")