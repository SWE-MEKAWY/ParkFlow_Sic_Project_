class ParkFlowError(Exception):
    def __init__(self, message="An error occurred in the ParkFlow system."):
        self.message = message
        super().__init__(self.message)


class DuplicateUserError(ParkFlowError):
    def __init__(self, username=None):
        msg = f"User with username '{username}' already exists." if username else "User already exists."
        super().__init__(msg)


class UserNotFoundError(ParkFlowError):
    def __init__(self, username=None):
        msg = f"User with username '{username}' not found." if username else "User not found."
        super().__init__(msg)


class NothingToUndoError(ParkFlowError):
    def __init__(self):
        super().__init__("There are no previous actions to undo.")


class NotSortedError(ParkFlowError):
    def __init__(self, field=None):
        msg = f"Operation failed: The dataset is not sorted ascending by field '{field}'." if field else "Operation failed: Input data must be sorted."
        super().__init__(msg)


class InvalidPlateError(ParkFlowError):
    def __init__(self, plate=None):
        msg = f"Invalid license plate format: '{plate}'. Must be 3 to 8 alphanumeric characters." if plate else "Invalid license plate format."
        super().__init__(msg)


class InvalidVehicleTypeError(ParkFlowError):
    def __init__(self, v_type=None):
        msg = f"Invalid vehicle type: '{v_type}'. Allowed types are: car, motorcycle, truck." if v_type else "Invalid vehicle type provided."
        super().__init__(msg)


class SlotOccupiedError(ParkFlowError):
    def __init__(self, floor=None, slot=None):
        msg = f"Parking slot ({floor}, {slot}) is already occupied." if floor is not None and slot is not None else "The selected parking slot is already occupied."
        super().__init__(msg)


class SlotEmptyError(ParkFlowError):
    def __init__(self, floor=None, slot=None):
        msg = f"Parking slot ({floor}, {slot}) is already empty." if floor is not None and slot is not None else "The selected parking slot is already empty."
        super().__init__(msg)


class VehicleAlreadyParkedError(ParkFlowError):
    def __init__(self, plate=None):
        msg = f"Vehicle with plate '{plate}' is already parked in the facility." if plate else "This vehicle is already parked."
        super().__init__(msg)


class VehicleNotParkedError(ParkFlowError):
    def __init__(self, plate=None):
        msg = f"Vehicle with plate '{plate}' is not found in the active parking records." if plate else "Vehicle is not currently parked."
        super().__init__(msg)


class WaitingListFullError(ParkFlowError):
    def __init__(self, max_limit=None):
        msg = f"Waiting list is full (maximum capacity: {max_limit}). Cannot accept more vehicles." if max_limit else "Waiting list has reached its maximum capacity."
        super().__init__(msg)


class AuthenticationError(ParkFlowError):
    def __init__(self, username=None):
        msg = f"Authentication failed for user: '{username}'." if username else "Authentication failed. Invalid credentials."
        super().__init__(msg)


class ReservationError(ParkFlowError):
    def __init__(self, reason=""):
        msg = f"Reservation error: {reason}" if reason else "Unable to complete the parking space reservation."
        super().__init__(msg)









































































# # PROPOSED additions (need Student 1's approval under the interface-change rule):
# class ParkFlowError(Exception):
#     """Base exception for ParkFlow project."""
#     pass

# class DuplicateUserError(ParkFlowError):
#     pass

# class UserNotFoundError(ParkFlowError):
#     pass

# class NothingToUndoError(ParkFlowError):
#     pass

# class InvalidPlateError(ParkFlowError):
#     pass

# class InvalidVehicleTypeError(ParkFlowError):
#     pass

# class SlotOccupiedError(ParkFlowError):
#     pass

# class SlotEmptyError(ParkFlowError):
#     pass

# class VehicleAlreadyParkedError(ParkFlowError):
#     pass

# class VehicleNotParkedError(ParkFlowError):
#     pass

# class WaitingListFullError(ParkFlowError):
#     pass

# class NotSortedError(ParkFlowError):
#     pass

# # PROPOSED additions (need Student 1's approval under the interface-change rule):
# class DuplicateUserError(ParkFlowError):
#     pass

# class UserNotFoundError(ParkFlowError):
#     pass
