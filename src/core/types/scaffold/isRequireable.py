from abc import ABC, abstractmethod


class IsRequireable(ABC):
	"""Defines whether subsequent children are required values."""
	
	@property
	@abstractmethod
	def Required(self) -> bool | None:
		"""Abstract property for defining whether the immutable value is required or not."""
		pass
