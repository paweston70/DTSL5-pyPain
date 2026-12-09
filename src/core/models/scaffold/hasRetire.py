from .isRetireeable import IsRetireeable

class HasRetire(IsRetireeable):
	"""Provides coverage for any retired records in other objects."""
	def __init__(self, retired):
		self.__retired = retired
		
	@property
	def retired(self):
		"""Returns the (Boolean) retired state for the child class."""
		return self.__retired
	
