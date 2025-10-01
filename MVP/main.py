from __future__ import annotations
import itertools

""" Model """
class Vehicle:
    def __init__(self, id: str, type: str, capacity: int):
        self.id = id
        self.type = type
        self.capacity = capacity

    def __repr__(self) -> str:
        return f"Vehicle: id={self.id!r}, type={self.type!r}, capacity={self.capacity}"

class TransportModel:
    def __init__(self):
        self.__vehicles: dict[int, Vehicle] = {}
        self.__id_gen = itertools.count(1)

    def add_vehicle(self, type: str, capacity: int) -> Vehicle:
        vid = next(self.__id_gen)
        v = Vehicle(id=vid, type=type, capacity=capacity)
        self.__vehicles[vid] = v
        return v

    def remove_vehicle(self, vid: str) -> bool:
        if int(vid) in self.__vehicles:
            del self.__vehicles[int(vid)]
            return True
        return False

    def update_capacity(self, vid: str, new_capacity: int) -> bool:
        v = self.__vehicles.get(int(vid))
        if v:
            v.capacity = new_capacity
            return True
        return False

    def list_vehicles(self) -> list[Vehicle]:
        return list(self.__vehicles.values())

    def find_by_type(self, type: str) -> list[Vehicle]:
        return [v for v in self.__vehicles.values() if v.type.lower() == type.lower()]


""" View """
class TransportView:
    def set_presenter(self, presenter: TransportPresenter):
        pass

    def show_message(self, message: str):
        pass

    def show_vehicles(self, vehicles: list[Vehicle]):
        pass

    def get_input(self, prompt: str) -> str:
        pass

    def refresh(self):
        pass


class ConsoleView(TransportView):
    def __init__(self):
        self.__presenter: TransportPresenter = None

    def set_presenter(self, presenter: 'TransportPresenter'):
        self.__presenter = presenter

    def show_message(self, message: str):
        print(message)

    def show_vehicles(self, vehicles: list[Vehicle]):
        if not vehicles:
            print("Nothing found")
            return
        print("Transports:")
        for v in vehicles:
            print(f"id={v.id}, Type: {v.type}, capacity: {v.capacity}")

    def get_input(self, prompt: str) -> str:
        return input(prompt)

    def refresh(self):
        self.__presenter.list_vehicles()


""" Presenter """
class TransportPresenter:
    def __init__(self, model: TransportModel, view: TransportView):
        self.__model = model
        self.__view = view
        self.__view.set_presenter(self)

    def add_vehicle(self, type: str, capacity: int):
        v = self.__model.add_vehicle(type, capacity)
        self.__view.show_message(f"Added: {v}")
        self.__view.refresh()

    def remove_vehicle_by_id(self, vid: str):
        result = self.__model.remove_vehicle(vid)
        if result:
            self.__view.show_message(f"Transport id={vid} deleted")
            self.__view.refresh()
        else:
            self.__view.show_message(f"Transport id={vid} not found")

    def update_capacity_by_id(self, vid: str, new_capacity: int):
        result = self.__model.update_capacity(vid, new_capacity)
        if result:
            self.__view.show_message(f"Capacity of transport id={vid} updated to {new_capacity}")
            self.__view.refresh()
        else:
            self.__view.show_message(f"Transport id={vid} not found")

    def list_vehicles(self):
        vehicles = self.__model.list_vehicles()
        self.__view.show_vehicles(vehicles)

    def find_by_type(self, type: str):
        vehicles = self.__model.find_by_type(type)
        self.__view.show_vehicles(vehicles)


if __name__ == "__main__":
    model = TransportModel()
    view = ConsoleView()
    presenter = TransportPresenter(model, view)

    presenter.add_vehicle("Truck", 30)
    presenter.add_vehicle("Bus", 50)
    presenter.add_vehicle("Car", 5)

    menu = """
    Commands:
      list|l                 - show all transports
      add|a <type> <cap>     - add transport (e.g. add Truck 500)
      remove|r <id>          - remove by id
      update|u <id> <cap>    - update capacity by id
      find|f <type>          - find by type
      help|h                 - print this menu
      quit|q                 - quit
    """
    view.show_message(menu)

    while True:
        try:
            raw = view.get_input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            view.show_message("Unexpected termination")
            break
        if not raw:
            continue
        parts = raw.split()
        cmd = parts[0].lower()
        args = parts[1:]

        match cmd:
            case "quit" | "q":
                view.show_message("That's it!")
                break
            case "help" | "h":
                view.show_message(menu)
            case "list" | "l":
                presenter.list_vehicles()
            case "add" | "a":
                if len(args) < 2:
                    view.show_message("Usage: a|add <type> <capacity>")
                    continue
                t = args[0]
                try:
                    cap = int(args[1])
                except ValueError:
                    view.show_message("capacity should be an integer value")
                    continue
                presenter.add_vehicle(t, cap)
            case "remove" | "r":
                if len(args) < 1:
                    view.show_message("Usage: r|remove <id>")
                    continue
                presenter.remove_vehicle_by_id(args[0])
            case "update" | "u":
                if len(args) < 2:
                    view.show_message("Usage: u|update <id> <capacity>")
                    continue
                try:
                    new_cap = int(args[1])
                except ValueError:
                    view.show_message("capacity should be an integer value")
                    continue
                presenter.update_capacity_by_id(args[0], new_cap)
            case "find" | "f":
                if len(args) < 1:
                    view.show_message("Usage: f|find <type>")
                    continue
                presenter.find_by_type(args[0])
            case _:
                view.show_message(f"Unknown command: {cmd}. Enter 'h|help' for menu.")
