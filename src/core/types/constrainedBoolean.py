"""
constrainedBoolean.py

Provides a type that enforces requirable limits on the Boolean value.
"""

from core.exceptions import ExceptionMessage, ConstrainedTypeException

from .scaffold import IsConstrainable, HasRequired

class ConstrainedBoolean(IsConstrainable, HasRequired):
	"""Provides constrained and strongly typed coverage for Boolean values."""
	
	def __init__(self, value:bool | None, 
					   required:bool | None = False) -> None:
		
		#	Make sure we're dealing with an bool or None from the off...
		if value is not None and not isinstance(value, bool):
			raise ConstrainedTypeException.InvalidAttributeArgument(ExceptionMessage.EXPECTED_BOOL_OR_NONE)
		#	Initialise HasRequired...
		HasRequired.__init__(self, required)
		#	Make sure we have a value if this is required...
		if self.Required and value is None:
			raise ConstrainedTypeException.ConstraintAssignmentMandatory(ExceptionMessage.REQUIRED_CONSTRAINT_FAILED)
		
		#	Finally, set the value...
		self.__value:bool | None = value
	
	@property
	def Value(self) -> bool | None:
		"""Returns the stored value for the constrained type."""
		return self.__value
	@Value.setter
	def Value(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
