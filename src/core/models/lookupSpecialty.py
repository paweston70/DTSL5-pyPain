class Specialty:
	"""A lookup item defining the specialty of the consultant. Note that this is a lookup item."""
	def __init__(self,
				 specialtyID:int, 
				 specialtyValue:str, 
				 isDeleted:bool = False):
		"""Defines the individual model settings.
		Args:
			specialtyID (int): The primary key value for the model item.
			specialtyValue (str): The descriptive value for the model item.
			isDeleted (bool, False): Whether the item has been soft deleted or not.
		"""
		self._specialtyID = specialtyID
		self._specialtyValue = specialtyValue
		self._isDeleted = isDeleted
	
	@property
	def SpecialtyID(self) -> int:
		"""Defines the SpecialtyID setting for the model.
		Returns:
			Returns an int containing the primary key value for the model item.
		"""
		return self._specialtyID
	
	@property
	def SpecialtyValue(self) -> str:
		"""Defines the SpecialtyValue setting for the model.
		Returns:
			Returns a str containing the descriptive value for the model item.
		"""
		return self._specialtyValue
	
	@property
	def IsDeleted(self) -> bool:
		"""Defines the IsDeleted setting for the model.
		Returns:
			Returns a bool defining whether the item has been soft deleted or not.
		"""
		return self._isDeleted
