from core.types import ConstrainedInteger, ConstrainedString, ConstrainedBoolean
from .scaffold import IsModellable, HasLookup


class Specialty(IsModellable, HasLookup):
	"""The Specialty model defines the structure for the lookup Specialty. A lookup item defining the Specialty of the Clinician class.
	"""
	def __init__(self,
				 identifier:ConstrainedInteger, 
				 lookupValue:ConstrainedString, 
				 isDeleted:ConstrainedBoolean):
		"""Defines the individual model settings.
		Args:
			identifier (ConstrainedInteger): The primary key value for the model item.
			lookupValue (ConstrainedString): The descriptive value for the model item.
			isDeleted (ConstrainedBoolean): Whether the item has been soft deleted or not.
		"""
		HasLookup.__init__(self, identifier=identifier, lookupValue=lookupValue, isDeleted=isDeleted)
