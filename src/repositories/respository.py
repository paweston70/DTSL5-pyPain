from abc import ABC, abstractmethod


class Repository[T, TId](Generic[T], ABC):
	
	@abstractmethod
	def GetById(self, id:TId) -> T | None:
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
