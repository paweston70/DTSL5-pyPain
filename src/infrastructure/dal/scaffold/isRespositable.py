from abc import ABC, abstractmethod
from ....core.types.constrainedIdentifier import ConstrainedIdentifier


class Repository[T](Generic[T], ABC):
	
	@abstractmethod
	def GetById(self, id:ConstrainedIdentifier) -> T | None:
		pass
	
	@abstractmethod	
	def Insert(self, item:T) -> None:
		pass
	
	@abstractmethod	
	def Update(self, item:T) -> None:
		pass
	
	@abstractmethod	
	def Delete(self, item:T) -> None:
		pass
