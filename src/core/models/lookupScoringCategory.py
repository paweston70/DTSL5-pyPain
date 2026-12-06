class ScoringCategory:
	"""The QuestionType model defines the structure for the lookup QuestionType. A lookup item defining the type of the question to be displayed. Note that this is purely a UI setting and does not affect the return value."""
	def __init__(self,
				 scoringCategoryID:int, 
				 ScoringCategoryValue:str, 
				 isDeleted:bool = False):
		"""Defines the individual model settings.
		Args:
			scoringCategoryD (int): The primary key value for the model item.
			ScoringCategoryValue (str): The descriptive value for the model item.
			isDeleted (bool, False): Whether the item has been soft deleted or not.
		"""
		self._scoringCategoryD = scoringCategoryID
		self._ScoringCategoryValue = ScoringCategoryValue
		self._isDeleted = isDeleted
	
	@property
	def ScoringCategoryID(self) -> int:
		"""Defines the scoringCategoryD setting for the model.
		Returns:
			Returns an int containing the primary key value for the model item.
		"""
		return self._scoringCategoryID
	
	@property
	def ScoringCategoryValue(self) -> str:
		"""Defines the ScoringCategoryValue setting for the model.
		Returns:
			Returns a str containing the descriptive value for the model item.
		"""
		return self._ScoringCategoryValue
	
	@property
	def IsDeleted(self) -> bool:
		"""Defines the IsDeleted setting for the model.
		Returns:
			Returns a bool defining whether the item has been soft deleted or not.
		"""
		return self._isDeleted
