class ParkFlowError(Exception):
    """Base exception for ParkFlow project."""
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