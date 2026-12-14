"""
hospitalNumber.py

Provides a constrained implementation of a hospital number; a key component of the Trust's operational domain.
"""

from .constrainedString import ConstrainedString
from ..configuration.configuration import Configuration
from ..exceptions import ExceptionMessage, ConstrainedTypeException

from .scaffold import IsConstrainable


class ConstrainedHospitalNumber(ConstrainedString):
	"""Provides a standard hospital number format for specific data elements.
	Notes:
		The standard format for a Hospital number is defined in the configurtation.py file.
		In this application all HospitalNumbers default to required.
	"""
	
	def __init__(self, value:str | None, required:bool = True) -> None:
		"""A domain specific value tester for Hospital Numbers. This class will ensure that it
		matches the standard hospital number format, outlined in the configuration script.
		
		Args:
			value (str | None): The value to assign to the ConstrainedString.
			required (bool = True): Whether the current constrained type is required or not.
		"""
		
		if value is not None and not isinstance(value, str):
			raise ConstrainedTypeException.InvalidAttributeArgument(ExceptionMessage.EXPECTED_STR_NONE)
		if HOSPITAL_NUMBER_PATTERN is None:
			raise ConstrainedTypeException.InvalidHospitalNumberConfiguration(ExceptionMessage.INVALID_CONFIGURATION)
		if value is not None and (len(value) != Configuration.HOSPITAL_NUMBER_LENGTH or 
											not Configuration.HOSPITAL_NUMBER_PATTERN.fullmatch(value)):
			raise ConstrainedTypeException.InvalidConstraintAssignment(ExceptionMessage.EXPECTED_HOSPITALNUMBER)
		ConstrainedString.__init__(self, value, HOSPITAL_NUMBER_LENGTH, required)
	
	@property
	def HospitalPattern(self) -> str:
		"""Returns the standard format for the regular expression used by the HOSPITAL_NUMBER_PATTERN to vaolidate the hospital number."""
		return HOSPITAL_NUMBER_REGEX
	@HospitalPattern.setter
	def HospitalPattern(self, value) -> None:
		raise ConstrainedTypeException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)