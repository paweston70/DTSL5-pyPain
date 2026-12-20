"""
Provides a grouping for all constrained types, allowing them to be referenced like an interface.
"""

from abc import ABC, abstractmethod

class IsConstrainable(ABC):
	
	@abstractmethod
	def __eq__(self, value) -> bool:
		pass
	
	@abstractmethod
	def __lt__(self, value) -> bool:
		pass
	
	@abstractmethod
	def __gt__(self, value) -> bool:
		pass
	
	@abstractmethod
	def __le__(self, value) -> bool:
		pass
	
	@abstractmethod
	def __ge__(self, value) -> bool:
		pass
	
	@abstractmethod
	def __hash__(self) -> int:
		pass
