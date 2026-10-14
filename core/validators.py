import re
from exceptions import InvalidPlateError, InvalidVehicleTypeError

def normalize_plate(plate):
    """Normalizes vehicle plate by removing spaces, hyphens, and converting to uppercase."""
    if not plate or not isinstance(plate, str):
        raise InvalidPlateError("Plate must be a non-empty string.")
    
    # Remove all spaces, hyphens, and special characters, then uppercase
    clean = re.sub(r'[\s\-]+', '', plate).upper()
    
    # Check pattern (3 to 8 alphanumeric characters)
    if not re.match(r'^[A-Z0-9]{3,8}$', clean):
        raise InvalidPlateError(f"Invalid plate format: {plate}")
        
    return clean

def validate_vehicle_type(v_type):
    """Validates and returns clean vehicle type."""
    if not v_type or not isinstance(v_type, str):
        raise InvalidVehicleTypeError("Vehicle type must be a string.")
        
    v_type_clean = v_type.strip().lower()
    allowed = ['car', 'motorcycle', 'truck']
    
    if v_type_clean not in allowed:
        raise InvalidVehicleTypeError(f"Unknown vehicle type: {v_type}. Must be one of {allowed}")
        
    return v_type_clean