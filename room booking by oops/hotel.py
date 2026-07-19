class Hotel:
    def __init__ (self):
        self.rooms= []

    def add_room(self, room):
        self.rooms.append(room)
        print("New room added and is now available for booking!")

    def display_room(self):
        if len(self.rooms)== 0:
            print("Sorry room not avilable!")
        else:
            for room in self.rooms:
                print(f"Room Number : {room.room_number}")
                print(f"Room Type   : {room.room_type}")
                print(f"Price       : ${room.price}")

                if room.is_booked:
                    print("Status      : Booked")
                else:
                    print("Status      : Available")

    def book_room(self,room_num):
        for room in self.rooms:
            if room.room_num == room_num:
                if room.is_booked == False:
                    room.is_booked = True
                    print("Room booking confirmed!")
                else:
                    print("Room not available!")
                    return
        print("room not found")

    def cancel_booking(self,room_num):
        for room in self.rooms:
            if room.room_num == room_num:
                if room.is_booked == True:
                        room.is_booked = False
                        print("Booking canceled successfully!")
                else:
                        print("room is not booked")
                        return
        print("room not found")