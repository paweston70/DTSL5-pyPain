"""
constrainedInteger.py

Provides a type that enforces requirable limits on the int value.
"""

from .scaffold import HasConstraints, HasRequired, IsRangeable, BaseInteger

from core.exceptions import ExceptionMessage, ConstrainedTypeException


class ConstrainedInteger(HasConstraints[int | None], IsRangeable[int], HasRequired, BaseInteger):
	
	def __init__(self, value:int | str | None, 
					   required:bool | None = False, 
					   minimum:int | None = None, 
					   maximum:int | None = None) -> None:
		
		#	Set Required...
		HasRequired.__init__(self, required)
		#	Integer range testing...
		self.__minimum = BaseInteger.ToValidInt(minimum, ExceptionMessage.INVALID_MIN_MAX_RANGE)
		self.__maximum = BaseInteger.ToValidInt(maximum, ExceptionMessage.INVALID_MIN_MAX_RANGE)
		#	Make sure the range is valid...
		if self.__minimum is not None and self.__maximum is not None and self.__minimum > self.__maximum:
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.INVALID_MIN_MAX_RANGE)
		#	Test ranges...
		value = BaseInteger.ToValidInt(value, ExceptionMessage.EXPECTED_INT_OR_NONE)
		if value is not None:
			if self.__minimum is not None and value < self.__minimum:
				raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXCEEDED_MINIMUM_RANGE)
			if self.__maximum is not None and value > self.__maximum:
				raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXCEEDED_MAXIMUM_RANGE)
		if self.Required is not None and self.Required and value is None:
			raise ConstrainedTypeException.ConstraintAssignmentMandatory(ExceptionMessage.REQUIRED_CONSTRAINT_FAILED)
		
		#	Finally, set the value...
		HasConstraints.__init__(self, value)
	
	@property
	def Minimum(self) -> int | None:
		"""Returns the minimum point in the int range."""
		return self.__minimum
	@Minimum.setter
	def Minimum(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Maximum(self) -> int | None:
		"""Returns the maximum point in the int range."""
		return self.__maximum
	@Maximum.setter
	def Maximum(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
