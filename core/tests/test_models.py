import unittest
import os
import sys
from datetime import datetime, timedelta

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from validators import normalize_plate
from exceptions import InvalidPlateError, SlotOccupiedError
from models import ParkingSpace, ParkingSession, build_grid
from storage import save_records, load_records

class TestStudent1(unittest.TestCase):

    def test_plate_normalization(self):
        self.assertEqual(normalize_plate(" abc 123 "), "ABC123")
        self.assertEqual(normalize_plate("a-b-c-1-2"), "ABC12")
        self.assertEqual(normalize_plate("A B  C  3"), "ABC3")
        
        with self.assertRaises(InvalidPlateError):
            normalize_plate("TOOLONGPLATE123456")
            
        with self.assertRaises(InvalidPlateError):
            normalize_plate("AB@#12")

    def test_fee_calculation(self):
        now = datetime.now()
        
        s1 = ParkingSession(1, "ABC123", "car", 0, 0, entry_time=now)
        fee1 = s1.close(now + timedelta(minutes=1))
        self.assertEqual(fee1, 10.0)

        s2 = ParkingSession(2, "ABC123", "car", 0, 0, entry_time=now)
        fee2 = s2.close(now + timedelta(minutes=61))
        self.assertEqual(fee2, 20.0)

        s3 = ParkingSession(3, "ABC123", "car", 0, 0, entry_time=now)
        fee3 = s3.close(now + timedelta(hours=3))
        self.assertEqual(fee3, 30.0)

        # Extended stay test (> 24 hours)
        s4 = ParkingSession(4, "TRK999", "truck", 0, 0, entry_time=now)
        fee4 = s4.close(now + timedelta(hours=25))
        self.assertEqual(fee4, 25 * 20.0)

    def test_parking_space_occupancy(self):
        space = ParkingSpace(0, 1)
        self.assertTrue(space.is_free())
        
        space.occupy("sess_1")
        self.assertFalse(space.is_free())
        
        with self.assertRaises(SlotOccupiedError):
            space.occupy("sess_2")
            
        released = space.release()
        self.assertEqual(released, "sess_1")
        self.assertTrue(space.is_free())

    def test_grid_builder(self):
        grid = build_grid(3, 10)
        self.assertEqual(len(grid), 3)
        self.assertEqual(len(grid[0]), 10)
        self.assertEqual(grid[0][0].floor, 0)
        self.assertEqual(grid[0][0].slot, 0)

    def test_save_load_round_trip(self):
        test_file = "data/test_temp.csv"
        data = [
            {'session_id': '1', 'plate': 'TEST01', 'vehicle_type': 'car', 'floor': '0', 'slot': '1', 'entry_time': '2026-01-01T10:00:00', 'exit_time': '2026-01-01T11:00:00', 'fee': '10.0'}
        ]
        fields = ['session_id', 'plate', 'vehicle_type', 'floor', 'slot', 'entry_time', 'exit_time', 'fee']
        
        save_records(test_file, data, fields)
        loaded = load_records(test_file)
        
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]['plate'], 'TEST01')
        
        if os.path.exists(test_file):
            os.remove(test_file)

    def test_missing_file_returns_empty(self):
        result = load_records("data/non_existent_file.csv")
        self.assertEqual(result, [])

if __name__ == '__main__':
    unittest.main()