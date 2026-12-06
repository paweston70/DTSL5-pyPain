from ...exceptions import ConstrainedTypeException, ExceptionMessage


class BaseInteger:
	
	#	Internal methods...
	@staticmethod
	def ToValidInt(value:int | None, exceptionMessage:str) -> int | None:
		"""Provides a method for converting different types to an integer.
		Args:
			value (int | None): An integer or None value that is to be tested.
			exceptionMessage (str): The exception message to be displayed on failure.
		Returns:
			Returns an integer (int) bearing the conversion (where necessary) of the supplied value."""
		if not isinstance(exceptionMessage, str):
			raise ConstrainedTypeException.BadAttributeTypeArgument(ExceptionMessage.EXPECTED_STR_NONE)
		if value is None:
			return None
		if isinstance(value, int):
			return value
		raise ConstrainedTypeException.BadAttributeTypeArgument(exceptionMessage)
