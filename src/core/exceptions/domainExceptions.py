"""
domainExceptions.py

Provides all relevant exceptions for the current layer of the architectural design. These exceptiions should be scopable to the 
current layer and provide testable checks to other layers.

This module has been structured further, to include a grouping mechanism for related exceptions. This concept will be adopted for
all other similar classes and exception structures.
"""

##	Exceptions for data mapping between factorty and models...
class FactoryResponseException:
	
	class FieldValidation(Exception):
		"""Provides an exception directly related to the interpretation of the data to its target (ConstrainedType) form."""
		pass
		
	class InvalidTypeException(Exception):
		"""An exception for recognising when factory response insertions are invalid types."""
		pass
	
	class CollectionIsFixed(Exception):
		"""Provides a method for blocking replacement of the underlying collection within a FactoryResponse object."""
		pass
	
	class ModelCreationExceptionEncountered(Exception):
		"""Provides an exception for failures on model creation, stemming from the model itself."""
		def __init__(self, 
					 message:str, 
					 field:str, 
					 modelException:Exception | None = None):
			"""Allows the definition of an exception that requires information about the source.
			Args:
				message (str): The message to be passed
				field (str): The name of the field effecting the issue
				modelException (Exception | None): The exception being returned by a class when the model creation fails."""
			Exception.__init__(self, message)
			self.__message = message
			self.__field = field
			self.__innerException = modelException
		
		@property
		def Message(self) -> str:
			return self.__message
			
		@property
		def Field(self) -> str:
			return self.__field
			
		@property
		def InnerException(self) -> Exception | None:
			return self.__innerException


##	Exception messages for constrained types. These will be raised if a type experiences a problem with its value ort attributes...
class ConstrainedTypeException:
	"""Provides a constrained structure for marrying multiple, related exceptions together."""
	
	class BadAttributeTypeArgument(Exception):
		"""An attempt to assign ."""
		pass

	class ConstraintAssignmentCannotBeNone(Exception):
		"""An attempt to assign a value to a constraint attribute that does not meet the criteria."""
		pass

	class InvalidAttributeArgument(Exception):
		"""Provides an exception class specifically for constrained types."""
		pass
	
	class InvalidConstraintAssignment(Exception):
		"""An attempt to assign a value to a constraint variable that does not meet the criteria."""
		pass

	class InvalidConstrainedTypeAssignment(Exception):
		"""An attempt to assign the wrong type to a variable that does not match the allowed types."""
		pass

	class InvalidHospitalNumberConfiguration(Exception):
		"""Used inside the HospitalNumber class to except a None or empty value for the configuration string."""
		pass
	
	class PropertyCannotBeChanged(Exception):
		"""Provides a method fro trapping changes to immutable properties."""
		pass
	
	class ImmutableValueException(Exception):
		"""Provides an immutability exception for constrained types, as they should not be changed, only initialised."""
		pass



##	Provides coverage for issues experienced while constructing a model...
class ModelException:
	"""Provides class level exceptions for models."""
	
	class ExpectedConstrainedType(Exception):
		"""Provides an immutability exception for models, as they should not be changed, only initialised."""
		pass
	
	class ExpectedAccountType(Exception):
		"""Provides an immutability exception for models, as they should not be changed, only initialised."""
		pass
	
	class ExpectedLookupType(Exception):
		"""Provides an immutability exception for models, as they should not be changed, only initialised."""
		pass
	
	class ImmutableValueException(Exception):
		"""Provides an immutability exception for models, as they should not be changed, only initialised."""
		pass
	
	class ValueOutOfBounds(Exception):
		"""Provides an immutability exception for models, as they should not be changed, only initialised."""
		pass



##	Exception messages - contain standard tewxt to be included in the exception classes...

class ExceptionMessage:
	"""Centralised messages for exceptions."""
	
	##	Configuration...
	
	INVALID_CONFIGURATION		= "Configured element is missing or incorrect."
	
	##	Constrained Types...
	
	CONSTRAINT_TYPE_INVALID		= "The supplied value is of the wrong type."
	REQUIRED_CONSTRAINT_FAILED	= "This is a required value, None returned."
	INVALID_MIN_MAX_RANGE		= "There is a problem with the minimum and maximum ranges."
	EXCEEDED_MINIMUM_RANGE		= "The value is outside of the minimum allowable range."
	EXCEEDED_MAXIMUM_RANGE		= "The value is outside of the maximum allowable range."
	EXCEEDED_MAXIMUM_SIZE		= "The value exceeds the maximum allowable size."
	
	##	Type specific...
	
	EXPECTED_HOSPITALNUMBER		= "Expected valid hospital number ('A000000' format)."
	EXPECTED_STR_NONE			= "Expected str."
	EXPECTED_STR_OR_NONE		= "Expected str or None."
	EXPECTED_BOOL_OR_NONE		= "Expected bool or None."
	EXPECTED_INT_OR_NONE		= "Expected int or None."
	EXPECTED_ISODATETIME_FORMAT	= "Expected ISO-8601 formatted str."
	EXPECTED_DATETIME_OR_NONE	= "Expected datetime, ISO-8601 formatted str or None."
	
	##	value specific...
	
	INVALID_VALUE				= "The supplied value is either of the wrong type or wrong format."
	
	##	Model exceptions...
	
	VALUE_IS_IMMUTABLE			= "The value being changed is immutable."
	EXPECTED_CONSTRAINED_TYPE	= "Bad argument - a ConstrainedType was expected."
	EXPECTED_ACCOUNT_TYPE		= "Bad argument - an Account was expected."
	EXPECTED_SPECIALTY_TYPE		= "Bad argument - a Specialty was expected."
	DATETIME_OUT_OF_BOUNDS		= "The specified date and time is outside of the expected range."
	
	##	Factory exceptions...
	
	INVALID_TYPE_SUPPLIED		= "Invalid type being added to the return type."
	COLLECTION_IS_FIXED			= "Cannot replace the existing model collection."