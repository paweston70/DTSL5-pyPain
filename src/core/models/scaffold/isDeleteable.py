from abc import ABC, abstractmethod

class IsDeleteable(ABC):
	
	@property
	@abstractmethod
	def IsDeleted(self) -> bool:
		...
