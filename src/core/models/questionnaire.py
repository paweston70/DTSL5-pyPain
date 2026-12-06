class Questionnaire:
	def __init__(self,
				 questionnaireID:int,
				 title:str,
				 description:str,
				 association:str,
				 attribution:str,
				 opened:str,
				 closed:str,
				 isDeleted:bool):
		"""Defines the Questionnaire object based on the supplied values.
		Args:
			questionnaireID (int) - Provides the int value for the QuestionnaireID property.
			title (str) - Provides the str value for the Title property.
			description (str) - Provides the str value for the Description property.
			association (str) - Provides the str value for the Association property.
			attribution (str) - Provides the str value for the Attribution property.
			opened (str) - Provides the str value for the Opened property.
			closed (str) - Provides the str value for the Closed property.
			isDeleted (bool) - Provides the bool value for the IsDeleted property.
		"""
		self._questionnaireID = questionnaireID
		self._title = title
		self._description = description
		self._association = association
		self._attribution = attribution
		self._opened = opened
		self._closed = closed
		self._isDeleted = isDeleted
	
	@property
	def QuestionnaireID(self) -> int:
		"""Returns the int value for the QuestionnaireID property.
		Returns:
			Returns an int value containing the questionnaireID field value."""
		return self._questionnaireID
		
	@property
	def Title(self) -> str:
		"""Returns the str value for the Title property.
		Returns:
			Returns an str value containing the title field value."""
		return self._title
		
	@property
	def Description(self) -> str:
		"""Returns the str value for the Description property.
		Returns:
			Returns an str value containing the description field value."""
		return self._description
		
	@property
	def Association(self) -> str:
		"""Returns the str value for the Association property.
		Returns:
			Returns an str value containing the association field value."""
		return self._association
		
	@property
	def Attribution(self) -> str:
		"""Returns the str value for the Attribution property.
		Returns:
			Returns an str value containing the attribution field value."""
		return self._attribution
		
	@property
	def Opened(self) -> str:
		"""Returns the str value for the Opened property.
		Returns:
			Returns an str value containing the opened field value."""
		return self._opened
		
	@property
	def Closed(self) -> str:
		"""Returns the str value for the Closed property.
		Returns:
			Returns an str value containing the closed field value."""
		return self._closed
		
	@property
	def IsDeleted(self) -> bool:
		"""Returns the bool value for the IsDeleted property.
		Returns:
			Returns an boo value containing the isDeletedl field value."""
		return self._isDeleted
