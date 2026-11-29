import Pyro5.api

from product import Product

HOST = "127.0.0.1"
PORT = 9000


@Pyro5.api.expose
class ProductImpl(Product):
    """Concrete remote Product implementation (equivalent to ProductImpl.java)."""

    def __init__(self, name: str, description: str, price: float) -> None:
        self.name = name
        self.description = description
        self.price = float(price)

    def get_name(self) -> str:
        return self.name

    def get_description(self) -> str:
        return self.description

    def get_price(self) -> float:
        return self.price


def main() -> None:
    try:
        print("Server is booting....")

        # Create remote product instances (matching Server.java)
        p1 = ProductImpl("Laptop", "Lenovo laptop", 800000.0)
        p2 = ProductImpl("Mobile", "MI 9 mobile", 24000.0)
        p3 = ProductImpl("Bag", "Branded bag", 800.0)
        p4 = ProductImpl("Charger", "MI Charger", 230.0)

        # Start the Pyro5 daemon on 127.0.0.1 (equivalent to UnicastRemoteObject.exportObject)
        with Pyro5.api.Daemon(host=HOST) as daemon:
            uri1 = daemon.register(p1)
            uri2 = daemon.register(p2)
            uri3 = daemon.register(p3)
            uri4 = daemon.register(p4)

            # Connect to the Pyro5 Name Server (equivalent to LocateRegistry.getRegistry)
            ns = Pyro5.api.locate_ns(host=HOST, port=PORT)

            # Register each exported object in the Name Server (equivalent to registry.bind)
            # Note: "ram" is preserved from Server.java's original binding for p2 (Mobile).
            bindings = [
                ("laptop", uri1),
                ("ram", uri2),
                ("bag", uri3),
                ("charger", uri4),
            ]
            for name, uri in bindings:
                ns.register(name, uri)
                print(f"Bound '{name}' -> {uri}")

            print(f"Server is ready and listening on {HOST} (Name Server port {PORT}).")
            print("Press Ctrl+C to stop the server.")
            daemon.requestLoop()

    except KeyboardInterrupt:
        print("\nServer shutting down...")
    except Exception as e:
        print(f"Server error: {e}")


if __name__ == "__main__":
    main()
