from abc import ABC, abstractmethod

class IsModel(ABC):
	"""Provides a method for defining that the child class is actually a method."""
	
	@property
	@abstractmethod
	def IsModel(self) -> bool:
		pass
		