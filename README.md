# Translating Java RMI Architecture to Python Distributed Objects (Pyro5)

**Student:** Jovan Krizstian N. Romano (`Dottermemes`)  
**Repository:** https://github.com/Dottermemes/romano-python-rmi-lab

---

## Objective
Analyze a multi-file **Java Remote Method Invocation (RMI)** project (`JAVA_RMI_IV`) and translate its core distributed object architecture into an equivalent Python-based distributed system using **Pyro5 (Python Remote Objects)**.

---

## Project Structure

```text
romano-python-rmi-lab/
├── product.py         # Remote interface / abstract base class (equivalent to Product.java)
├── server.py          # Remote ProductImpl class, daemon setup, and Name Server bindings (equivalent to Server.java, ProductImpl.java, and ServerImpl.java)
├── client.py          # Name Server lookup and remote method invocation (equivalent to Client.java)
├── requirements.txt   # Python dependencies (Pyro5)
├── .gitignore         # Excludes virtual environments and Python cache files
└── README.md          # Project overview and instructions on how to run the project
```

---

## Java RMI to Python Pyro5 Architectural Mapping

| Java RMI Component (`JAVA_RMI_IV`) | Python Pyro5 Equivalent (`romano-python-rmi-lab`) | Purpose |
| :--- | :--- | :--- |
| `interface Product extends Remote` (`Product.java`) | `class Product(ABC)` with `@abstractmethod` (`product.py`) | Defines the shared remote contract (`get_name`, `get_description`, `get_price`) |
| `class ProductImpl implements Product` (`ProductImpl.java`) | `@Pyro5.api.expose class ProductImpl(Product)` (`server.py`) | Implements the remote object and exposes its methods over the network |
| `UnicastRemoteObject.exportObject(obj, 0)` | `uri = daemon.register(obj)` on `Pyro5.api.Daemon(host="127.0.0.1")` | Exports each product instance and generates a remote object URI |
| External `rmiregistry 9000` | `python -m Pyro5.nameserver -n 127.0.0.1 -p 9000` | Central registry mapping logical names to remote object URIs |
| `LocateRegistry.getRegistry("127.0.0.1", 9000)` | `ns = Pyro5.api.locate_ns(host="127.0.0.1", port=9000)` | Connects both server and client to the local Name Server |
| `registry.bind("laptop", stub1)` | `ns.register("laptop", uri1)` | Registers each exported object under its lookup name |
| RMI background listener | `daemon.requestLoop()` | Keeps the server active and listening for remote method calls |
| `(Product) registry.lookup("laptop")` | `uri = ns.lookup("laptop")` + `Pyro5.api.Proxy(uri)` | Creates a client-side proxy that forwards method calls to the remote server |

> **Note:** In the original `Server.java`, `p2` (`Mobile`, `"MI 9 mobile"`, `24000.0`) is bound under the registry key `"ram"`, and `ServerImpl.java` is empty. This translation preserves the original bindings (`"laptop"`, `"ram"`, `"bag"`, and `"charger"`) for 1:1 parity.

---

## Prerequisites
- Python 3.8+ installed on your machine
- `pip` (Python package installer)

---

## Installation & Setup (Windows / VS Code Terminal)

1. **Clone the repository:**
   ```powershell
   git clone [https://github.com/Dottermemes/romano-python-rmi-lab.git](https://github.com/Dottermemes/romano-python-rmi-lab.git)
   cd romano-python-rmi-lab
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```powershell
   python -m pip install -r requirements.txt
   ```

---

## How to Run the Project

Open **three separate terminals** (each with `.venv\Scripts\activate` enabled inside the project folder) and run them in the following order:

### Terminal 1 — Start the Pyro5 Name Server
```powershell
python -m Pyro5.nameserver -n 127.0.0.1 -p 9000
```
Leave this terminal running. Expected output:
```text
Not starting broadcast server for localhost.
NS running on 127.0.0.1:9000 (127.0.0.1)
URI = PYRO:Pyro.NameServer@127.0.0.1:9000
```

### Terminal 2 — Start the Remote Object Server
```powershell
python server.py
```
Leave this terminal running. Expected output:
```text
Server is booting....
Bound 'laptop' -> PYRO:obj_...@127.0.0.1:...
Bound 'ram' -> PYRO:obj_...@127.0.0.1:...
Bound 'bag' -> PYRO:obj_...@127.0.0.1:...
Bound 'charger' -> PYRO:obj_...@127.0.0.1:...
Server is ready and listening on 127.0.0.1 (Name Server port 9000).
Press Ctrl+C to stop the server.
```

### Terminal 3 — Run the Client
```powershell
python client.py
```
Expected output:
```text
Name: Laptop
Description: Lenovo laptop
Price: 800000.0
```

---

## Stopping the Application
When finished testing, press `Ctrl + C` in Terminal 2 (`server.py`) and then `Ctrl + C` in Terminal 1 (`Pyro5 Name Server`) to shut both processes down cleanly.
