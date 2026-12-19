from core.types import ConstrainedInteger, ConstrainedString, ConstrainedBoolean
from .scaffold import IsModellable, HasLookup


class ScoringCategory(IsModellable, HasLookup):
	"""The ScoringCategory model defines the structure for the lookup ScoringCategory. A lookup item defining the score mode 
	of the question. Note that this is purely a UI setting and does not affect the return value."""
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
