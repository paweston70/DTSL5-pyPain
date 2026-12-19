from .isIdentifiable import IsIdentifiable

from core.types.constrainedIdentifier import ConstrainedIdentifier
from core.exceptions import ModelException, ExceptionMessage


class HasIdentifier(IsIdentifiable):
	
	##	Constructor...
	
	def __init__(self, id:ConstrainedIdentifier):
		"""Creates the base identifier for the record with a matching new record attribute.
		Args:
			id (ConstrainedIdentifier): This is the ID to be assigned to the record. Values of None or -1 will instigate a new record."""
		if not isinstance(id, ConstrainedIdentifier):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		self.__identifier = id
	
	
	##	Properties...
	
	@property
	def Identifier(self) -> ConstrainedIdentifier:
		return self.__identifier
	@Identifier.setter
	def Identifier(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def IsNewRecord(self) -> bool:
		return self.__identifier.IsNewID
	@IsNewRecord.setter
	def IsNewRecord(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	##	Methods...
	
	def __eq__(self, value):
		isMatch =  (type(value) is type(self) and
					value.Identifier == self.Identifier)
		return isMatch