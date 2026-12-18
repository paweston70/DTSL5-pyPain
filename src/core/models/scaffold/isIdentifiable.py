from abc import ABC, abstractmethod

from core.types import ConstrainedIdentifier

class IsIdentifiable(ABC):
	"""Defines the abstract base class for the Identifier."""
	
	@property
	@abstractmethod
	def IsNewRecord(self) -> bool:
		"""Determines if the current record is a new record or not. To be a new record, utilise the IsNewID attribute of the ConstrainedIdentifier."""
		pass
	
	@property
	@abstractmethod
	def Identifier(self) -> ConstrainedIdentifier:
		"""Returns the identity for this record."""
		pass
