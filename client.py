import Pyro5.api

HOST = "127.0.0.1"
PORT = 9000


def main() -> None:
    try:
        # Locate the Pyro5 Name Server (equivalent to LocateRegistry.getRegistry)
        ns = Pyro5.api.locate_ns(host=HOST, port=PORT)

        # Look up the remote "laptop" object (equivalent to registry.lookup("laptop"))
        uri = ns.lookup("laptop")

        with Pyro5.api.Proxy(uri) as laptop:
            laptop_name = laptop.get_name()
            laptop_description = laptop.get_description()
            price = laptop.get_price()

            print(f"Name: {laptop_name}")
            print(f"Description: {laptop_description}")
            print(f"Price: {price}")

    except Exception as e:
        print(f"Exception in client side: {e}")


if __name__ == "__main__":
    main()
