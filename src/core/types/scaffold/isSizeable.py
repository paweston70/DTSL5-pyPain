from abc import ABC, abstractmethod


class IsSizeable(ABC):
	"""Defines whether subsequent children are Sized values."""
	
	@property
	@abstractmethod
	def Size(self) -> int | None:
		"""Abstract property for defining a maximum size. Note: if a column size is open, then this type can be omitted."""
		pass
