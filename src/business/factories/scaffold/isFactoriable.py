"""
isFactoriable.py

Provides a basic abstract class for providing individual and listed models of type T.
"""

from abc import ABC, abstractmethod

from ....core.configuration import Configuration


class IsFactoriable[T](ABC):
	
	@classmethod
	@abstractmethod
	def CreateModel(cls, record:Configuration.DataRecord) -> FactoryResponse[T]:
		pass
	
	@classmethod
	@abstractmethod
	def CreateModels(cls, records:Configuration.DataRecordSet) -> FactoryResponse[T]:
		pass
