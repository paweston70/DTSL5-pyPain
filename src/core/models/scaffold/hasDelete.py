from .isDeleteable import IsDeleteable

class HasDelete(IsDeleteable):
	"""Provides coverage for any deleted records in other objects."""
	def __init__(self, deleted):
		self.__deleted = deleted
		
	@property
	def Deleted(self):
		"""Returns the (Boolean) deletion state for the child class."""
		return self.__deleted
	
	