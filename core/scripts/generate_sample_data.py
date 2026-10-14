import os
import random
from datetime import datetime, timedelta
import sys
import csv

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from core.config import SESSIONS_CSV, SESSION_FIELDS, USERS_CSV, USER_FIELDS
from models import Admin, Employee, Customer

def generate():
    random.seed(42)
    
    vehicles = [
        ('ABC' + str(i).zfill(3), random.choice(['car', 'car', 'motorcycle', 'truck']))
        for i in range(100, 200)
    ]
    
    start_date = datetime.now() - timedelta(days=30)
    records = []
    
    for i in range(1, 286):
        plate, v_type = random.choice(vehicles)
        entry_offset = random.randint(0, 30 * 24 * 3600)
        entry_time = start_date + timedelta(seconds=entry_offset)
        duration = random.randint(15 * 60, 5 * 3600)
        exit_time = entry_time + timedelta(seconds=duration)
        
        floor = random.randint(0, 2)
        slot = random.randint(0, 9)
        
        hours = (duration + 3599) // 3600
        rate = {'car': 10.0, 'motorcycle': 5.0, 'truck': 20.0}[v_type]
        fee = hours * rate
        
        records.append({
            'session_id': str(i),
            'plate': plate,
            'vehicle_type': v_type,
            'floor': floor,
            'slot': slot,
            'entry_time': entry_time.isoformat(),
            'exit_time': exit_time.isoformat(),
            'fee': fee
        })

    dirty_rows = [
        {'session_id': '286', 'plate': 'DIRTY01', 'vehicle_type': 'car', 'floor': 0, 'slot': 1, 'entry_time': start_date.isoformat(), 'exit_time': '', 'fee': 0.0},
        {'session_id': '287', 'plate': 'DIRTY02', 'vehicle_type': 'truck', 'floor': 1, 'slot': 2, 'entry_time': start_date.isoformat(), 'exit_time': '', 'fee': 0.0},
        {'session_id': '288', 'plate': 'DIRTY03', 'vehicle_type': 'motorcycle', 'floor': 2, 'slot': 3, 'entry_time': start_date.isoformat(), 'exit_time': '', 'fee': 0.0},
        {'session_id': '289', 'plate': 'DIRTY04', 'vehicle_type': 'car', 'floor': 0, 'slot': 4, 'entry_time': start_date.isoformat(), 'exit_time': '', 'fee': 0.0},
        {'session_id': '290', 'plate': 'DIRTY05', 'vehicle_type': 'car', 'floor': 1, 'slot': 5, 'entry_time': start_date.isoformat(), 'exit_time': '', 'fee': 0.0},
        
        {'session_id': '291', 'plate': 'INVALID_PLATE_TOO_LONG_123', 'vehicle_type': 'car', 'floor': 0, 'slot': 1, 'entry_time': start_date.isoformat(), 'exit_time': (start_date + timedelta(hours=1)).isoformat(), 'fee': 10.0},
        {'session_id': '292', 'plate': '!!@@', 'vehicle_type': 'car', 'floor': 0, 'slot': 2, 'entry_time': start_date.isoformat(), 'exit_time': (start_date + timedelta(hours=1)).isoformat(), 'fee': 10.0},
        {'session_id': '293', 'plate': '12', 'vehicle_type': 'motorcycle', 'floor': 0, 'slot': 3, 'entry_time': start_date.isoformat(), 'exit_time': (start_date + timedelta(hours=1)).isoformat(), 'fee': 5.0},
        {'session_id': '294', 'plate': 'BAD PLATE', 'vehicle_type': 'truck', 'floor': 0, 'slot': 4, 'entry_time': start_date.isoformat(), 'exit_time': (start_date + timedelta(hours=1)).isoformat(), 'fee': 20.0},
        {'session_id': '295', 'plate': '#####', 'vehicle_type': 'car', 'floor': 0, 'slot': 5, 'entry_time': start_date.isoformat(), 'exit_time': (start_date + timedelta(hours=1)).isoformat(), 'fee': 10.0},
        
        {'session_id': '296', 'plate': 'NEG001', 'vehicle_type': 'car', 'floor': 0, 'slot': 1, 'entry_time': start_date.isoformat(), 'exit_time': (start_date - timedelta(hours=2)).isoformat(), 'fee': -20.0},
        {'session_id': '297', 'plate': 'NEG002', 'vehicle_type': 'motorcycle', 'floor': 1, 'slot': 2, 'entry_time': start_date.isoformat(), 'exit_time': (start_date - timedelta(hours=1)).isoformat(), 'fee': -5.0},
        {'session_id': '298', 'plate': 'NEG003', 'vehicle_type': 'truck', 'floor': 2, 'slot': 3, 'entry_time': start_date.isoformat(), 'exit_time': (start_date - timedelta(hours=3)).isoformat(), 'fee': -60.0},
        {'session_id': '299', 'plate': 'NEG004', 'vehicle_type': 'car', 'floor': 0, 'slot': 4, 'entry_time': start_date.isoformat(), 'exit_time': (start_date - timedelta(hours=5)).isoformat(), 'fee': -50.0},
        {'session_id': '300', 'plate': 'NEG005', 'vehicle_type': 'car', 'floor': 1, 'slot': 5, 'entry_time': start_date.isoformat(), 'exit_time': (start_date - timedelta(minutes=30)).isoformat(), 'fee': -10.0},
    ]

    records.extend(dirty_rows)

    os.makedirs(os.path.dirname(SESSIONS_CSV), exist_ok=True)
    with open(SESSIONS_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=SESSION_FIELDS)
        writer.writeheader()
        writer.writerows(records)

    users = [
        Admin('1', 'admin_boss', 'admin@parkflow.com'),
        Employee('2', 'emp_john', 'john@parkflow.com'),
        Customer('3', 'cust_sarah', 'sarah@gmail.com', has_history=True),
        Customer('4', 'cust_alex', 'alex@gmail.com', has_history=False)
    ]

    os.makedirs(os.path.dirname(USERS_CSV), exist_ok=True)
    with open(USERS_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=USER_FIELDS)
        writer.writeheader()
        for u in users:
            writer.writerow(u.to_dict())

    print("Sample data generated successfully.")

if __name__ == '__main__':
    generate()