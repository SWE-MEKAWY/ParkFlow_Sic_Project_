# PLACEHOLDER: Student 1 owns the real exceptions.py.
# These are only here so Student 2's code and tests can run on their own.
# When Student 1 merges the real file, delete this one.

class ParkFlowError(Exception):
    """Base class for all ParkFlow errors."""


class NothingToUndoError(ParkFlowError):
    pass


class NotSortedError(ParkFlowError):
    pass


# PROPOSED additions (need Student 1's approval under the interface-change rule):
class DuplicateUserError(ParkFlowError):
    pass


class UserNotFoundError(ParkFlowError):
    pass