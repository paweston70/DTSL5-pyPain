from core.types import ConstrainedInteger, ConstrainedString, ConstrainedBoolean
from core.exceptions import ModelException, ExceptionMessage

from .isLookupable import IsLookupable


class HasLookup(IsLookupable):
	"""This is the base lookup definition for all other lookups."""
	def __init__(self,
				 lookupID:ConstrainedInteger, 
				 lookupValue:ConstrainedString, 
				 isDeleted:ConstrainedBoolean) -> None:
		"""Defines the individual model settings.
		Args:
			lookupID (ConstrainedInteger): The primary key value for the model item.
			lookupValue (ConstrainedString): The descriptive value for the model item.
			isDeleted (ConstrainedBoolean, False): Whether the item has been soft deleted or not.
		"""
		
		if lookupID is None or not isinstance(lookupID, ConstrainedInteger):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if lookupValue is None or not isinstance(lookupValue, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if isDeleted is None or not isinstance(isDeleted, ConstrainedBoolean ):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__lookupID = lookupID
		self.__lookupValue = lookupValue
		self.__isDeleted = isDeleted
	
	@property
	def LookupID(self) -> ConstrainedInteger:
		"""Defines the LookupID setting for the model.
		Returns:
			Returns an ConstrainedInteger containing the primary key value for the model item.
		"""
		return self.__lookupID
	@LookupID.setter
	def LookupID(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def LookupValue(self) -> ConstrainedString:
		"""Defines the LookupValue setting for the model.
		Returns:
			Returns a ConstrainedBoolean containing determining whether the lookup item has been deleted.
		"""
		return self.__lookupValue
	@LookupValue.setter
	def LookupValue(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def IsDeleted(self) -> ConstrainedBoolean:
		"""Defines the isDeleted setting for the model.
		Returns:
			Returns a ConstrainedString containing the descriptive value for the model item.
		"""
		return self.__isDeleted
	@IsDeleted.setter
	def IsDeleted(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
