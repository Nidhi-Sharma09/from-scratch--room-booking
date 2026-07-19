class Room:
    def __init__ (self,room_num, room_type, price):
        self.room_num= room_num
        self.room_type= room_type
        self.price= price
        self.is_booked= False