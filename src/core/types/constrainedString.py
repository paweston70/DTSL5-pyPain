"""
src/core/types/constrainedString.py

Provides a type that allows enforceable limits on the form of the string.
"""

from .scaffold import IsConstrainable, IsSizeable, HasRequired, BaseInteger

from core.exceptions import ExceptionMessage, ConstrainedTypeException


class ConstrainedString(IsConstrainable, IsSizeable, HasRequired, BaseInteger):
	
	##	Constructor...
	
	def __init__(self, value:str | None, size:int | None = None, required:bool | None = False) -> None:
		"""Constructor defines the value and constraints assigned against the given variable.
		Args:
			value (str | None): The value to assign to the ConstrainedString.
			size (int | None): The maximum size of the given string value.
			required (bool | None): Whether the current constrained type is required or not."""
		#	Make sure we're dealing with an str or None from the off...
		if value is not None and not isinstance(value, str):
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXPECTED_STR_OR_NONE)
		#	Set required...
		HasRequired.__init__(self, required)
		#	Check the length...
		self.__size = BaseInteger.ToValidInt(size, ExceptionMessage.CONSTRAINT_TYPE_INVALID)
		if self.__size is not None and self.__size < 1:
			raise ConstrainedTypeException.InvalidAttributeArgument(ExceptionMessage.EXCEEDED_MINIMUM_RANGE)
		if self.__size is not None and self.__size > 0 and value is not None and (len(value) > self.__size):
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXCEEDED_MAXIMUM_SIZE)
		if self.Required is not None and self.Required and (value is None or len(value) == 0):
			raise ConstrainedTypeException.ConstraintAssignmentMandatory(ExceptionMessage.REQUIRED_CONSTRAINT_FAILED)
		#	Finally, set the value...
		self.__value = value
	
	
	##	Properties...
	
	@property
	def Size(self) -> int | None:
		"""Returns the string size for the value child class."""
		return self.__size
	@Size.setter
	def Size(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Value(self) -> str | None:
		"""Returns the stored value for the constrained type."""
		return self.__value
	@Value.setter
	def Value(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
