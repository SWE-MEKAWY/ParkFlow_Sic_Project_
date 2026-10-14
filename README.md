# ParkFlow_Sic_Project_

The business logic of the parking lot. This part decides who parks where, who waits, who leaves and what can be undone. It has **no printing, no Streamlit and no file reading**: the UI calls these methods and shows the results or the errors.

## My files

| File | Purpose |
|---|---|
| `core/parking_service.py` | The `ParkingLot` class (the whole logic) |
| `tests/test_parking_service.py` | Unit tests for every public method |
| `tests/test_end_to_end.py` | Full scenarios on the default lot (3 floors x 10 slots) |
| `tests/stubs.py` | Temporary `Stack`, `Queue`, `HashTable` until Student 2's real ones are used |

## What ParkingLot holds

| Attribute | Structure | Purpose |
|---|---|---|
| `grid` | 2D list of `ParkingSpace` (S1) | free / occupied spaces |
| `_waiting` | Queue (S2) | cars waiting for a space, first in first out |
| `_waiting_plates` | Python set | fast "is this plate waiting?" check |
| `_active` | HashTable (S2) | plate -> active `ParkingSession`, O(1) lookup |
| `_actions` | Stack (S2) | every action (park, queue, exit) for undo and recent actions |
| `_history` | list | closed sessions |
| `_users` | HashTable (S2) | username -> `User` |

## Usage

```python
from core.parking_service import ParkingLot

lot = ParkingLot()                         # 3 floors x 10 slots, 10 waiting max
r = lot.park_vehicle("ABC 123", "car")     # {'status': 'parked', 'floor': 0, 'slot': 0, ...}
r = lot.exit_vehicle("abc123")             # {'closed': session, 'fee': ..., 'promoted': ...}
lot.undo_last_action()                     # undoes the last park or queue-join
print(lot.get_occupancy())
```

Every error is a `ParkFlowError`, so the UI only needs to catch that one type.

## Public methods

| Method | Returns | Raises |
|---|---|---|
| `park_vehicle(plate, vehicle_type, now=None)` | `{'status': 'parked', plate, floor, slot, session}` or `{'status': 'queued', plate, position}` | `InvalidPlateError`, `InvalidVehicleTypeError`, `DuplicateVehicleError`, `WaitingListFullError` |
| `exit_vehicle(plate, now=None)` | `{'closed': session, 'fee': number, 'promoted': session or None}` | `InvalidPlateError`, `VehicleNotFoundError` |
| `undo_last_action()` | `{'undone': 'park' or 'queue', 'plate': ...}` | `NothingToUndoError`, `UndoNotAllowedError`, `InvalidStateError` |
| `is_full()` | `bool` | |
| `get_session(plate)` | active session or `None` | `InvalidPlateError` |
| `get_active_sessions()` | list of sessions | |
| `get_waiting_list()` | list of dicts in FIFO order (the queue is not changed) | |
| `get_history()` | list of closed sessions | |
| `load_history(sessions)` | adds already-closed sessions (for example from the CSV) | |
| `get_recent_actions(n=10)` | newest first (the stack is not changed) | |
| `get_free_spaces()` | list of `(floor, slot)` | |
| `get_occupancy()` | dict: `total`, `occupied`, `free`, `waiting`, `occupancy_rate`, `by_floor` | |
| `load_users(users)` | fills the users table | `InvalidStateError` (duplicate username) |
| `get_user(username)` | `User` or `None` (ignores case and spaces) | |
| `snapshot()` | JSON-safe dict of the whole parking state | |
| `restore(snap)` | rebuilds the lot, all or nothing | `InvalidStateError` |

The optional `now` argument lets tests pass a fixed time. The real app passes nothing and gets the current time.

## How it works

**Parking (greedy).** Each space has a distance from the entrance: `floor_index * 100 + slot_index`. `park_vehicle` scans the whole grid and takes the free space with the smallest distance. If the lot is full the car joins the waiting queue, or `WaitingListFullError` is raised when the queue is full too.

**Exit.** The session is found in the hash table, closed (fee and duration), the space is freed and the session moves to history. Then the first waiting car is dequeued into the freed space.

**Undo.** A stack records every action. Undo reverses a park (the session is deleted, not added to history) or a queue-join (the car leaves the end of the queue). An exit cannot be undone.

**Snapshot and restore.** `snapshot()` turns the parked cars, waiting list, history and action stack into a plain dictionary. `restore()` builds a fresh lot from it and only replaces the real one if every check passed, so a bad snapshot never leaves the lot half-restored.

## Design decisions

- **Why greedy:** a car's cost depends only on its own space, spaces are independent and departure times are unknown, so the nearest free space is the best choice at that moment. One scan of 30 spaces is O(F x S).
- **Why exit is not undoable:** exit calculates a fee, writes history and may promote a waiting car. Undoing it would mean re-opening a paid session and removing the promoted car. The exit stays on the stack as a marker, so undo can never go past it.
- **Why a separate set for waiting plates:** a Queue only gives access to its front, so the set makes the duplicate check fast.
- **Why users are not in the snapshot:** accounts are not parking state, and a restore must never delete accounts.

## Running the tests

From the project root (the folder that contains `core/` and `tests/`):

```
pip install pytest
python -m pytest -v
```
