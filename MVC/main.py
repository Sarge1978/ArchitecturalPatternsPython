""" Classical MVC """

""" Model """
class TransportModel:
    def __init__(self):
        self.__transports = []
        self.__observers = []

    def add_observer(self, observer):
        # registering View
        self.__observers.append(observer)

    def notify_observers(self):
        for observer in self.__observers:
            observer.update(self.__transports)

    def add_transport(self, transport_type: str, capacity: int):
        self.__transports.append({'type': transport_type, 'capacity': capacity})
        self.notify_observers()

    def find_by_type(self, transport_type: str):
        # list comprehension
        return [t for t in self.__transports if t['type'].lower() == transport_type.lower()]

    def get_all_transports(self):
        # to not allow to modify transport list outside
        return self.__transports.copy()


""" View """
class TransportView:
    def __init__(self, model: TransportModel):
        model.add_observer(self)

    def print_transports(self, transports, action_message: str, empty_message: str):
        print(f"\n{action_message}...")
        if transports:
            for idx, t in enumerate(transports, start=1):
                print(f"{idx}. Type: {t['type']}, capacity: {t['capacity']}")
        else:
            print(empty_message)

    def update(self, transports):
        """ Used by Model """
        self.print_transports(transports, action_message="Transports updated", empty_message="No transports to be updated.")


""" Controller """
class TransportController:
    def __init__(self, model: TransportModel, view: TransportView):
        self.__model = model
        self.__view = view

    def add_transport(self, transport_type: str, capacity: int):
        self.__model.add_transport(transport_type, capacity)

    def find_transport_by_type(self, transport_type: str):
        result = self.__model.find_by_type(transport_type)
        self.__view.print_transports(result, action_message=f"Finding {transport_type}", empty_message="Nothing found.")


if __name__ == "__main__":
    model = TransportModel()
    view = TransportView(model)
    controller = TransportController(model, view)

    controller.add_transport("Bus", 40)
    controller.add_transport("Tram", 120)
    controller.add_transport("Taxi", 4)

    controller.find_transport_by_type("Tram")
    controller.find_transport_by_type("Bus")
    controller.find_transport_by_type("Car")
