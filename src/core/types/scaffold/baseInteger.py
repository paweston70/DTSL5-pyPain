from ...exceptions import ConstrainedTypeException, ExceptionMessage


class BaseInteger:
	
	#	Internal methods...
	@staticmethod
	def ToValidInt(value:int | str | None, exceptionMessage:str) -> int | None:
		"""Provides a method for converting different types to an integer.
		Args:
			value (int | str | None): An integer, string or None value that is to be tested.
			exceptionMessage (str): The exception message to be displayed on failure.
		Returns:
			Returns an integer (int) bearing the conversion (where necessary) of the supplied value."""
		_tempValue = str(value)
		try:
			_tempValue = int(_tempValue)
		except Exception as ex:
			_tempValue = None
		if not isinstance(exceptionMessage, str):
			raise ConstrainedTypeException.BadAttributeTypeArgument(ExceptionMessage.EXPECTED_STR_NONE)
		if value is None:
			return None
		if isinstance(_tempValue, int):
			return _tempValue
		raise ConstrainedTypeException.InvalidConstraintAssignment(exceptionMessage)
