# 🚘 ParkFlow | Smart Parking Management System

**ParkFlow** is a full-featured, web-based Smart Parking Management System built with **Python**, **Streamlit**, and **Pandas**. Designed with custom fundamental data structures and classic algorithms from scratch, ParkFlow manages multi-floor parking allocations, automated waiting queues, returning-customer space reservations, dynamic billing, and real-time operational analytics.

---

## ✨ Key Features

### 🏢 Intelligent Parking & Queue Operations
* **Proximity-Based Slot Allocation:** Automatically assigns incoming vehicles to the nearest available space across 3 floors (10 slots per floor) using a weighted distance formula (`floor * 100 + slot`).
* **Automated Waiting List (FIFO):** When the facility reaches capacity, incoming vehicles (up to 10 max) are seamlessly placed into a custom `Queue`. Upon any vehicle exit, the next waiting vehicle is automatically promoted into the newly freed space.
* **Smart Space Reservations:** Returning customers with prior parking history can pre-reserve the best available parking spot for their registered license plates.
* **Action History & Undo Mechanism:** Tracks operations (`park`, `queue`, `reserve`, `exit`) using a LIFO `Stack`, allowing operators to undo the latest state-changing action while safeguarding finalized financial transactions (`exit` actions cannot be undone once billed).

### 💰 Automated Billing & Validation
* **Tiered Hourly Pricing:** Calculates fees based on vehicle category (`Car`: $10.00/hr, `Motorcycle`: $5.00/hr, `Truck`: $20.00/hr), rounding up to the nearest hour with a 1-hour minimum charge.
* **Strict Input Normalization:** Automatically strips spaces/hyphens and validates license plates against a strict `3–8` uppercase alphanumeric regex pattern (`^[A-Z0-9]{3,8}$`).

### 🔐 Role-Based Access Control (RBAC)
* **Admin:** Full access to the **📊 Dashboard**, **🕒 History**, **⚙️ Operations**, and **🚗 Driver Portal**, plus employee account creation and deletion.
* **Gate Operator (Employee):** Dedicated access to **⚙️ Operations** and **🕒 History** for managing live check-ins, check-outs, and queues.
* **Customer / Driver:** Access to the **🚗 Driver Portal** to manage registered vehicles, view history, and reserve parking slots.

### 📊 Data Analytics & Reporting
* **Automated Data Cleaning Pipeline:** Sanitizes raw session logs using `pandas`, coercing timestamps, backfilling missing durations, filtering negative anomalies, and generating data-drop reports.
* **Business Intelligence Insights:** Computes summary metrics (total sessions, total revenue, average stay duration) and automatically identifies peak entry hours, highest-demand floors, most common vehicle types, and top-performing revenue days.

---

## 🧠 Data Structures & Algorithms (Built from Scratch)

ParkFlow implements custom data structures and algorithmic benchmarking modules in `core/` without relying on built-in high-level shortcuts:

| Component | Implementation | Application in ParkFlow | Complexity / Metrics Tracked |
| :--- | :--- | :--- | :--- |
| **`HashTable`** | Separate chaining (`53` buckets, polynomial rolling hash with multiplier `31`) | $O(1)$ average-case lookup for active parking sessions by plate and user registry management | Tracks key comparisons via `get_with_comparisons()` |
| **`Stack`** | LIFO array-backed structure | Stores chronological operator actions to power `undo_last_action()` | $O(1)$ `push`, `pop`, and `peek` |
| **`Queue`** | FIFO list-backed structure | Manages the vehicle waiting list fairly (First-Come, First-Served) | $O(1)$ `enqueue`, $O(n)$ `dequeue` |
| **Sorting** | **Insertion Sort** & **Merge Sort** | Sorts session and history records ascending or descending by any field | Tracks `comparisons`, `shifts` (Insertion), and `recursive_calls` (Merge) via `compare_sorts()` |
| **Searching** | **Sequential Search** & **Binary Search** | Searches records by exact match or case-insensitive partial substring; Binary Search verifies sort order first | Returns `(matches/index, comparisons)` and raises `NotSortedError` if unsorted |

---

## 📂 Project Architecture

```text
ParkFlow/
├── app.py                   # Streamlit entry point, custom CSS theme, and RBAC tab routing
├── core/
│   ├── config.py            # System constants, rates, regex patterns, and CSV file paths
│   ├── models.py            # OOP domain models (Vehicle, User subclasses, ParkingSpace, ParkingSession)
│   ├── structures.py        # Custom Stack, Queue, HashTable (chaining), and UserRegistry
│   ├── parking_service.py   # Core ParkingLot engine (park, exit, reserve, undo, occupancy)
│   ├── user_service.py      # UserManager authentication, registration, and plate linking
│   ├── searching.py         # Sequential Search (exact/partial) and Binary Search with comparison counters
│   ├── sorting.py           # Insertion Sort, Merge Sort, and algorithmic comparison benchmarking
│   ├── analytics.py         # Pandas data cleaning pipeline, aggregations, and automated insights
│   ├── storage.py           # CSV persistence layer (save/load for sessions, parked, waiting, users)
│   ├── validators.py        # Plate normalization and vehicle type validation functions
│   └── exceptions.py        # Custom exception hierarchy inheriting from ParkFlowError
├── ui/                      # Streamlit UI modules
│   ├── state.py             # Session state initialization and active user management
│   ├── auth.py              # Landing page, login/registration forms, and sidebar navigation
│   ├── dashboard_tab.py     # Admin analytics and visual metrics
│   ├── operations_tab.py    # Gate operator controls (park, exit, queue, undo)
│   ├── history_tab.py       # Session logs, sorting, and searching interface
│   └── driver_tab.py        # Customer portal for vehicle registration and slot reservation
└── data/                    # Auto-generated CSV storage directory
    ├── sessions.csv         # Historical closed parking sessions
    ├── parked.csv           # Currently active parking sessions
    ├── waiting.csv          # Vehicles currently in the waiting queue
    └── users.csv            # Registered Admins, Employees, and Customers
```

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd ParkFlow
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install required dependencies:**
   ParkFlow relies on `streamlit` for the web interface and `pandas` for analytics:
   ```bash
   pip install streamlit pandas
   ```

4. **Launch the application:**
   ```bash
   streamlit run app.py
   ```

---

## 🛠️ Configuration & Business Rules

System parameters are centralized in `core/config.py` and `core/user_service.py`:

* **Facility Dimensions:** `FLOORS = 3`, `SLOTS_PER_FLOOR = 10` (30 total spaces).
* **Waiting Queue Capacity:** `MAX_WAITING = 10` vehicles.
* **Hourly Vehicle Rates:**
  * `motorcycle`: **$5.00 / hr**
  * `car`: **$10.00 / hr**
  * `truck`: **$20.00 / hr**
* **Validation Constraints:**
  * **License Plates:** `3` to `8` uppercase alphanumeric characters (`^[A-Z0-9]{3,8}$`), unique across all customer accounts.
  * **Usernames:** Minimum `3` characters; alphanumeric, dots, hyphens, and underscores allowed (`^[a-zA-Z0-9_.-]+$`).
  * **Passwords:** Minimum `6` characters.
  * **Phone Numbers:** `8` to `15` digits (`^\d{8,15}$`).

---

## 🛡️ Custom Exception Hierarchy

All domain errors inherit from the base `ParkFlowError` class in `core/exceptions.py` to ensure clean error handling across the UI and service layers:

* **User & Auth Errors:** `AuthenticationError`, `DuplicateUserError`, `UserNotFoundError`
* **Vehicle & Validation Errors:** `InvalidPlateError`, `InvalidVehicleTypeError`, `VehicleAlreadyParkedError` (`DuplicateVehicleError`), `VehicleNotParkedError` (`VehicleNotFoundError`)
* **Facility & State Errors:** `SlotOccupiedError`, `SlotEmptyError`, `WaitingListFullError`, `ReservationError`, `InvalidStateError`
* **Algorithm & Action Stack Errors:** `NothingToUndoError`, `UndoNotAllowedError`, `NotSortedError`