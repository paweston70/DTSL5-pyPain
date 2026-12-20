from . import IsConstrainable
from core.exceptions import ConstrainedTypeException, ExceptionMessage


class HasConstraints[T](IsConstrainable):
	
	##	Constructor...
	
	def __init__(self, value:T) -> None:
		self.__value = value
	
	
	##	Properties...
	
	@property
	def Value(self) -> T:
		"""Returns the stored value for the constrained type."""
		return self.__value
	@Value.setter
	def Value(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	##	Operators...
	
	def __eq__(self, value) -> bool:
		if (isinstance(value, HasConstraints)):
			return self.__value == value.Value
		return self.__value == value
	
	def __lt__(self, value) -> bool:
		if (isinstance(value, HasConstraints)):
			return self.__value < value.Value
		return self.__value < value
	
	def __gt__(self, value) -> bool:
		if (isinstance(value, HasConstraints)):
			return self.__value > value.Value
		return self.__value > value
	
	def __le__(self, value) -> bool:
		if (isinstance(value, HasConstraints)):
			return self.__value <= value.Value
		return self.__value <= value
	
	def __ge__(self, value) -> bool:
		if (isinstance(value, HasConstraints)):
			return self.__value >= value.Value
		return self.__value >= value
	
	def __hash__(self) -> int:
		return hash(self.__value)
