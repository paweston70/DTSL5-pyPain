from .constrainedInteger import ConstrainedInteger
from ...exceptions import ConstrainedTypeException, ExceptionMessage

from ..configuration import NEW_RECORD_IDENTIFIER

class ConstrainedIdentifier(ConstrainedInteger):
	
	def __init__(self, id:int | None) -> None:
		"""Creates the given identifier, based on the underlying ConstrainedInteger class.
		Args:
			id (int | None): Defines the indentifier based on the value of id. When None or -1, a new record is assumed."""
		if id is None: 
			id = NEW_RECORD_IDENTIFIER
		if not isinstance(id, int) or id == 0 or id < NEW_RECORD_IDENTIFIER or isinstance(id, bool):
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.ValueOutOfBounds)
		ConstrainedInteger.__init__(self, id, required=True)
	
	@property
	def IsNewID(self) -> bool:
		return self.Value == NEW_RECORD_IDENTIFIER
	@IsNewID.setter
	def IsNewID(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
