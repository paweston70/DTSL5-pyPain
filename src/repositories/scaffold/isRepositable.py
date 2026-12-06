from abc import ABC, abstractmethod

class IsRepositable(ABC):
	@abstractmethod
	@property
	def Read(self):
		pass