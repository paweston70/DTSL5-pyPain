from abc import ABC, abstractmethod

from core.types import ConstrainedBoolean, ConstrainedInteger, ConstrainedString

class IsLookupable(ABC):
	"""Defines a lookup item."""
	
	@property
	@abstractmethod
	def LookupID(self) -> ConstrainedInteger:
		"""Abstract property for defining a unique lookup ID."""
		pass
	
	@property
	@abstractmethod
	def LookupValue(self) -> ConstrainedString:
		"""Abstract property for defining a descriptive value."""
		pass
	
	@property
	@abstractmethod
	def IsDeleted(self) -> ConstrainedBoolean:
		"""Abstract property for defining a deletion flag."""
		pass
