from __future__ import annotations
import itertools

""" Model """
class Vehicle:
    def __init__(self, id: int, type: str, capacity: int):
        self.id = id
        self.type = type
        self.capacity = capacity

class TransportModel:
    def __init__(self):
        self.__vehicles: dict[int, Vehicle] = {}
        self.__id_gen = itertools.count(1)

    def add_vehicle(self, type: str, capacity: int) -> Vehicle:
        id = next(self.__id_gen)
        vehicle = Vehicle(id, type, capacity)
        self.__vehicles[id] = vehicle
        return vehicle

    def get_vehicle_by_id(self, vid: int) -> Vehicle | None:
        return self.__vehicles.get(vid)

    def get_vehicles(self) -> list[Vehicle]:
        return list(self.__vehicles.values())

""" Template """
class TransportTemplate:
    @staticmethod
    def show_list(vehicles: list[Vehicle]):
        print("\nTransport(s) found:")
        for v in vehicles:
            print(f"id={v.id}: Type: {v.type}, capacity: {v.capacity}")

    @staticmethod
    def show_details(vehicle: Vehicle | None):
        if vehicle:
            print(f"\nDetails: id={vehicle.id}, Type: {vehicle.type}, capacity: {vehicle.capacity}")
        else:
            print("Transport not found")

    @staticmethod
    def show_message(message: str):
        print(f"{message}...")

""" View """
class TransportView:
    def __init__(self, model: TransportModel):
        self.__model = model

    def add_vehicle(self, type: str, capacity: int):
        v = self.__model.add_vehicle(type, capacity)
        TransportTemplate.show_message(f"Added transport id={v.id}")

    def show_vehicle_by_id(self, vid: int):
        TransportTemplate.show_details(self.__model.get_vehicle_by_id(vid))

    def list_vehicles(self):
        TransportTemplate.show_list(self.__model.get_vehicles())


if __name__ == "__main__":
    model = TransportModel()
    view = TransportView(model)

    view.add_vehicle("Bus", 50)
    view.add_vehicle("Train", 300)
    view.add_vehicle("Car", 4)

    view.list_vehicles()
    view.show_vehicle_by_id(2)
