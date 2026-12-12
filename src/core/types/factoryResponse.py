"""
factoryResponse.py

Provides a native class for responding to factory requests. It will return either an individual record or list of records, dependent on the mode recquested.
"""

from ..exceptions.domainExceptions import FactoryResponseException, ExceptionMessage, ModelException

class FactoryResponse[T:IsModellable]:
	
	def __init__(self, entity:T | list[T] | None) -> None:
		self.__collection:list[T] = []
		if entity is None:
			return
		elif isinstance(entity, IsModellable):
			self.__collection.append(entity)
		elif isinstance(entity, (list)):
			for item in entity:
				if isinstance(item, IsModellable):
					self.__collection.append(item)
				else:
					raise FactoryResponseException.InvalidTypeException(ExceptionMessage.INVALID_TYPE_SUPPLIED)
		else:
			raise FactoryResponseException.InvalidTypeException(ExceptionMessage.INVALID_TYPE_SUPPLIED)
	
	@property
	def Collection(self, T) -> list[T]:
		return self.__collection
	@Collection.setter
	def Collection(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)