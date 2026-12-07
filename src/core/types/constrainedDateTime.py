"""
constrainedDateTime.py

Provides a type that enforces requirable, minimisable and maximisable limits on the DateTime value.
"""

from datetime import date, datetime, time

from .scaffold import HasRequired, IsRangeable

from ...exceptions import ExceptionMessage, ConstrainedTypeException
from ..configuration import ConstrainedTypeConfiguration


class ConstrainedDateTime(HasRequired, IsRangeable[datetime]):
	"""Provides constrained and strongly typed coverage for datetimes."""
	
	def __init__(self, value:date | datetime | time | str | None, 
					   required:bool | None = False, 
					   minimum:datetime | None = None, 
					   maximum:datetime | None = None) -> None:
		"""Initialises the class with all immutable data.
		Args:
			value (date | datetime | time | str | None): The date and time to be converted. (See notes)
			required (bool | None): A Boolean value indicating that the field is mandatory.
			minimum (datetime | None): A date and time indicating the lower requirement for the value. If None, then this is ignored.
			maximum (datetime | None): A date and time indicating the upper requirement for the value. If None, then this is ignored."""
		#	Initialise...
		_tempdate:datetime | None = None
		
		#	Set required...
		HasRequired.__init__(self, required)
		
		#	Date-time date range matching with a switch if the dates are the wrong way round...
		_tempdate = self.__toValidDateTime(value)
		self.__minimum = self.__toValidDateTime(minimum)
		self.__maximum = self.__toValidDateTime(maximum)
		#	Make sure the range is valid...
		if self.__minimum is not None and self.__maximum is not None and self.__minimum > self.__maximum:
			raise ConstrainedTypeException.InvalidAttributeArgument(ExceptionMessage.INVALID_MIN_MAX_RANGE)
		#	Test ranges...
		if self.__minimum is not None and _tempdate is not None and _tempdate < self.__minimum:
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXCEEDED_MINIMUM_RANGE)
		if self.__maximum is not None and _tempdate is not None and _tempdate > self.__maximum:
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXCEEDED_MAXIMUM_RANGE)
		if self.Required and _tempdate is None:
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.REQUIRED_CONSTRAINT_FAILED)
		
		#	Finally, set the value...
		self._value = _tempdate
	
	@property
	def Value(self) -> datetime | None:
		"""Returns the stored value for the constrained type."""
		return self._value
	@Value.setter
	def Value(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Required(self) -> bool | None:
		"""Returns the mandatory nature of the value child class."""
		return self._required
	@Required.setter
	def Required(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Minimum(self) -> datetime | None:
		"""Returns the minimum point in the date range."""
		return self.__minimum
	@Minimum.setter
	def Minimum(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Maximum(self) -> datetime | None:
		"""Returns the maximum point in the date range."""
		return self.__maximum
	@Maximum.setter
	def Maximum(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	#	Internal methods...
	
	def __toValidDateTime(self, value:date | datetime | time | str | None) -> datetime | None:
		"""Provides a method for converting different types to a date and time.
		Returns:
			Returns a datetime bearing the conversion (where necessary) of the supplied value."""
		if value is None:
			return None
		if not isinstance(value, (date, datetime, time, str)):
			raise ConstrainedTypeException.BadAttributeTypeArgument(ExceptionMessage.EXPECTED_DATETIME_OR_NONE)
		if isinstance(value, str):
			try:
				return datetime.fromisoformat(value)
			except ValueError as _ex:
				raise ConstrainedTypeException.BadAttributeTypeArgument(ExceptionMessage.EXPECTED_DATETIME_OR_NONE)
		if isinstance(value, datetime):
			return value
		if isinstance(value, date):
			return datetime.combine(value, time(0, 0, 0))
		if isinstance(value, time):
			return datetime.combine(ConstrainedTypeConfiguration.BASE_DATETIME_EPOCH.date(), value)
		raise ConstrainedTypeException.BadAttributeTypeArgument(ExceptionMessage.EXPECTED_DATETIME_OR_NONE)
