from abc import ABC, abstractmethod


class IsRangeable[T](ABC):
	"""Defines whether subsequent children have a defined range to apply to a value."""
	
	@property
	@abstractmethod
	def Minimum(self) -> T | None:
		"""Abstract property for defining a minimum value."""
		pass
	
	@property
	@abstractmethod
	def Maximum(self) -> T | None:
		"""Abstract property for defining a maximum value."""
		pass
