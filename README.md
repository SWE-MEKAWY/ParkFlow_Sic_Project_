# ParkFlow - Smart Parking Management System

Core models, validation rules, data storage, and sample data generator for Student 1.

## Structure
- `core/config.py`: Constants and file paths.
- `exceptions.py`: Custom exception hierarchy.
- `validators.py`: Data input validation and plate normalization.
- `models.py`: Vehicle classes, ParkingSpace, and ParkingSession.
- `storage.py`: CSV import and export helpers.
- `scripts/generate_sample_data.py`: Script to seed sample CSV with dirty data.

## Running Tests
```bash
python -m unittest tests/test_models.py
