import math
from datetime import datetime
from exceptions import SlotOccupiedError, SlotEmptyError
from validators import normalize_plate, validate_vehicle_type

class Vehicle:
    def __init__(self, plate, vehicle_type):
        self.plate = normalize_plate(plate)
        self.vehicle_type = validate_vehicle_type(vehicle_type)

    def hourly_rate(self):
        rates = {'car': 10.0, 'motorcycle': 5.0, 'truck': 20.0}
        return rates.get(self.vehicle_type, 10.0)


class Car(Vehicle):
    def __init__(self, plate):
        super().__init__(plate, 'car')


class Motorcycle(Vehicle):
    def __init__(self, plate):
        super().__init__(plate, 'motorcycle')


class Truck(Vehicle):
    def __init__(self, plate):
        super().__init__(plate, 'truck')


class ParkingSpace:
    def __init__(self, floor, slot):
        self.floor = floor
        self.slot = slot
        self.occupied_by = None

    def occupy(self, session_id):
        if self.occupied_by is not None:
            raise SlotOccupiedError(f"Space ({self.floor}, {self.slot}) is already occupied.")
        self.occupied_by = session_id

    def release(self):
        if self.occupied_by is None:
            raise SlotEmptyError(f"Space ({self.floor}, {self.slot}) is already empty.")
        val = self.occupied_by
        self.occupied_by = None
        return val

    def is_free(self):
        return self.occupied_by is None

    def to_dict(self):
        return {
            'floor': self.floor,
            'slot': self.slot,
            'occupied_by': self.occupied_by
        }


class ParkingSession:
    def __init__(self, session_id, plate, vehicle_type, floor, slot, entry_time=None, exit_time=None, fee=0.0):
        self.session_id = str(session_id)
        self.plate = normalize_plate(plate)
        self.vehicle_type = validate_vehicle_type(vehicle_type)
        self.floor = int(floor)
        self.slot = int(slot)
        
        if entry_time is None:
            self.entry_time = datetime.now()
        elif isinstance(entry_time, str):
            self.entry_time = datetime.fromisoformat(entry_time)
        else:
            self.entry_time = entry_time
            
        if isinstance(exit_time, str):
            self.exit_time = datetime.fromisoformat(exit_time)
        else:
            self.exit_time = exit_time
            
        self.fee = float(fee)

    def close(self, now=None):
        if now is None:
            now = datetime.now()
        elif isinstance(now, str):
            now = datetime.fromisoformat(now)
            
        self.exit_time = now
        duration_seconds = (self.exit_time - self.entry_time).total_seconds()
        
        if duration_seconds < 0:
            self.fee = 0.0
            return self.fee

        hours = math.ceil(duration_seconds / 3600.0)
        if hours == 0:
            hours = 1
            
        dummy_v = Vehicle(self.plate, self.vehicle_type)
        self.fee = hours * dummy_v.hourly_rate()
        return self.fee

    def to_dict(self):
        return {
            'session_id': self.session_id,
            'plate': self.plate,
            'vehicle_type': self.vehicle_type,
            'floor': self.floor,
            'slot': self.slot,
            'entry_time': self.entry_time.isoformat() if self.entry_time else '',
            'exit_time': self.exit_time.isoformat() if self.exit_time else '',
            'fee': self.fee
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            session_id=data.get('session_id'),
            plate=data.get('plate'),
            vehicle_type=data.get('vehicle_type'),
            floor=data.get('floor'),
            slot=data.get('slot'),
            entry_time=data.get('entry_time'),
            exit_time=data.get('exit_time'),
            fee=data.get('fee', 0.0)
        )


def build_grid(floors=3, slots_per_floor=10):
    grid = []
    for f in range(floors):
        floor_spaces = []
        for s in range(slots_per_floor):
            floor_spaces.append(ParkingSpace(f, s))
        grid.append(floor_spaces)
    return grid