class QuestionType:
	"""The QuestionType model defines the structure for the lookup QuestionType. A lookup item defining the type of the question to be displayed. Note that this is purely a UI setting and does not affect the return value."""
	def __init__(self,
				 questionTypeID:int, 
				 questionTypeValue:str, 
				 isDeleted:bool = False):
		"""Defines the individual model settings.
		Args:
			questionTypeID (int): The primary key value for the model item.
			questionTypeValue (str): The descriptive value for the model item.
			isDeleted (bool, False): Whether the item has been soft deleted or not.
		"""
		self._questionTypeID = questionTypeID
		self._questionTypeValue = questionTypeValue
		self._isDeleted = isDeleted
	
	@property
	def QuestionTypeID(self) -> int:
		"""Defines the QuestionTypeID setting for the model.
		Returns:
			Returns an int containing the primary key value for the model item.
		"""
		return self._questionTypeID
	
	@property
	def QuestionTypeValue(self) -> str:
		"""Defines the QuestionTypeValue setting for the model.
		Returns:
			Returns a str containing the descriptive value for the model item.
		"""
		return self._questionTypeValue
	
	@property
	def IsDeleted(self) -> bool:
		"""Defines the IsDeleted setting for the model.
		Returns:
			Returns a bool defining whether the item has been soft deleted or not.
		"""
		return self._isDeleted
