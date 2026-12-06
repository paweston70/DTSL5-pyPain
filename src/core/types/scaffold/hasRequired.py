from .isRequireable import IsRequireable

from ...exceptions import ConstrainedTypeException, ExceptionMessage


class HasRequired(IsRequireable):
	"""Defines whether subsequent children are required values."""
	
	def __init__(self, required:bool | None = None):
		"""Allows the definition of the base class values.
		Args:
			required (bool | None): Defines the Boolean requirement of the type. If None, then False is assumed."""
		if required is not None and not isinstance(required, bool):
			raise ConstrainedTypeException.InvalidAttributeArgument(ExceptionMessage.EXPECTED_BOOL_OR_NONE)
		self.__required = False if required is None else required
	
	@property
	def Required(self) -> bool:
		"""Abstract property for defining whether the immutable value is required or not."""
		return self.__required
	@Required.setter
	def Required(self, required) -> None:
		raise ConstrainedTypeException.PropertyCannotBeChanged(ExceptionMessage.required_IS_IMMUTABLE)
