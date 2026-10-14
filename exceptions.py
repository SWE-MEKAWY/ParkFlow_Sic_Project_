# PROPOSED additions (need Student 1's approval under the interface-change rule):
class ParkFlowError(Exception):
    """Base exception for ParkFlow project."""
    pass

class DuplicateUserError(ParkFlowError):
    pass

class UserNotFoundError(ParkFlowError):
    pass

class NothingToUndoError(ParkFlowError):
    pass

class InvalidPlateError(ParkFlowError):
    pass

class InvalidVehicleTypeError(ParkFlowError):
    pass

class SlotOccupiedError(ParkFlowError):
    pass

class SlotEmptyError(ParkFlowError):
    pass

class VehicleAlreadyParkedError(ParkFlowError):
    pass

class VehicleNotParkedError(ParkFlowError):
    pass

class WaitingListFullError(ParkFlowError):
    pass

class NotSortedError(ParkFlowError):
    pass

# PROPOSED additions (need Student 1's approval under the interface-change rule):
class DuplicateUserError(ParkFlowError):
    pass

class UserNotFoundError(ParkFlowError):
    pass
