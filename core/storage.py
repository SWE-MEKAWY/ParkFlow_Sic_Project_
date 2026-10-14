import csv
import os

def save_records(filepath, records, fieldnames):
    """Safely saves records to a CSV file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for rec in records:
            if isinstance(rec, dict):
                writer.writerow(rec)
            elif hasattr(rec, 'to_dict'):
                writer.writerow(rec.to_dict())

def load_records(filepath):
    """Safely loads records from a CSV file, returns empty list if missing or corrupted."""
    if not os.path.exists(filepath):
        return []
    
    records = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(dict(row))
    except Exception:
        return []
        
    return records