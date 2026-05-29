from enum import Enum 
from abc import ABC


class VehicleType(Enum):
    TWO_WHEELERS = "TWO_WHEELERS"
    THREE_WHEELERS = "THREE_WHEELERS"
    FOUR_WHEELERS = "FOUR_WHEELERS"


class ParkingSpot(ABC):
    def __init__(self, type):
        self.type = type
        self.is_occupied = False
        self.vehcile = None 

    def is_available(self):
        return not self.is_occupied
    
    def park_vehicle(self, type, vehicle):
        ## verify vehicle
        if type == self.type:
            self.is_occuped = True 
            self.vehcile = vehicle
            print(f"The vehicle {type} is been parked here.") 
        else:
            print("This spot is not for this type of vehicle")

    def unpark_vehicle(self):
        self.is_occuped = False 
        self.vehcile = None
        print("Vehcile is been unparked")

# class NewVehcile()


class TWO_WHEELERS_Vehicle(ParkingSpot):
    def __init__(self, type = VehicleType.TWO_WHEELERS):
        super().__init__(type)

class THREE_WHEELERS_Vehicle(ParkingSpot):
    def __init__(self, type = VehicleType.THREE_WHEELERS):
        super().__init__(type)   

class FOUR_WHEELERS_Vehicle(ParkingSpot):
    def __init__(self, type = VehicleType.FOUR_WHEELERS):
        super().__init__(type)   

class Vehicle(ABC):
    def __init__(self,type,plate_no):    ## can implement here start time and end time, for price calculation
        self.type = type
        self.plate_no = plate_no


class ParkingLot:
    def __init__(self,two_wheelers_no, three_wheelers_no, four_wheelers_no):
        self.parking_detail = {
            VehicleType.TWO_WHEELERS: two_wheelers_no,
            VehicleType.THREE_WHEELERS: three_wheelers_no,      ## not cache, 
            VehicleType.FOUR_WHEELERS: four_wheelers_no,
        } 

        self.parking_slots = {
            VehicleType.TWO_WHEELERS: [TWO_WHEELERS_Vehicle() for _ in range(two_wheelers_no)],
            VehicleType.THREE_WHEELERS: [THREE_WHEELERS_Vehicle() for _ in range(three_wheelers_no)],      ## 
            VehicleType.FOUR_WHEELERS: [FOUR_WHEELERS_Vehicle() for _ in range(four_wheelers_no)],
        } 

    def current_vehicle_parking_details(self):   
        return self.parking_detail
    
    def find_available_slot(self,vehicle_type):
        ## find parking slot helper function
        for slot in self.parking_slots[vehicle_type]:
            if slot.is_available():
                return slot

    def issue_parking_tickets(self, vehicle_plate_no, vehicle_type):
        vehicle = Vehicle(vehicle_type, vehicle_plate_no)  
        ## Check if parking available 
        if self.parking_detail[vehicle_type] > 0:
            slot = self.find_available_slot(vehicle_type)
            slot.park_vehicle(vehicle_type, vehicle)
            self.parking_detail[vehicle_type] -= 1
            return slot
        else:
            # raise ValueError("We cannot park vehicle, Not parking slot available.")
            print("We cannot park vehicle, Not parking slot available.")

    def unpark_vehicle(self, slot):
        slot.unpark_vehicle()
        self.parking_detail[slot.type] += 1
        

if __name__ == "__main__":
    park_space = ParkingLot(two_wheelers_no=5 , three_wheelers_no=3, four_wheelers_no=1)

    ## lets park a vehicle
    print("Current parking details ", park_space.current_vehicle_parking_details())
    vehicle1 = park_space.issue_parking_tickets(vehicle_plate_no="RJ23SF5325", vehicle_type=VehicleType.FOUR_WHEELERS)
    vehicle2 = park_space.issue_parking_tickets(vehicle_plate_no="RJ23SF5375", vehicle_type=VehicleType.FOUR_WHEELERS)

    ## lets unpark vehicle1 and then park vehcile2
    print("Current parking details ", park_space.current_vehicle_parking_details())
    park_space.unpark_vehicle(vehicle1)
    vehicle2 = park_space.issue_parking_tickets(vehicle_plate_no="RJ23SF5375", vehicle_type=VehicleType.FOUR_WHEELERS)


