class QuestionnaireQuestion:
	def __init__(self,
				 questionID:int,
				 questionnaireID:int,
				 questionOrder:int,
				 question:str,
				 questionTypeID:int,
				 scoringCategory:int,
				 randomiseAnswers:bool,
				 isRetired:bool) -> None:
		"""Defines a QuestionnaireQuestion object based on the supplied values.
		Args:
			questionID (int) - Provides the int value for the QuestionID property.
			questionnaireID (int) - Provides the int value for the QuestionnaireID property.
			questionOrder (int) - Provides the int value for the QuestionOrder property.
			question (str) - Provides the str value for the Question property.
			questionTypeID (int) - Provides the int value for the QuestionTypeID property.
			scoringCategory (int) - Provides the int value for the ScoringCategory property.
			randomiseAnswers (bool) - Provides the bool value for the RandomiseAnswers property.
			isRetired (bool) - Provides the bool value for the IsRetired property.
		"""
		self._questionID
		self._questionnaireID
		self._questionOrder
		self._question
		self._questionTypeID
		self._scoringCategory
		self._randomiseAnswers
		self._isRetired
	
	def QuestionID(self) -> int:
		"""Returns a int containing the questionID value."""
		return self._questionID
		
	def QuestionnaireID(self) -> int:
		"""Returns a int containing the questionnaireID value."""
		return self._questionnaireID
		
	def QuestionOrder(self) -> int:
		"""Returns a int containing the questionOrder value."""
		return self._questionOrder
		
	def Question(self) -> str:
		"""Returns a str containing the question value."""
		return self._question
		
	def QuestionTypeID(self) -> int:
		"""Returns a int containing the questionTypeID value."""
		return self._questionTypeID
		
	def ScoringCategory(self) -> int:
		"""Returns a int containing the scoringCategory value."""
		return self._scoringCategory
		
	def RandomiseAnswers(self) -> bool:
		"""Returns a bool containing the randomiseAnswers value."""
		return self._randomiseAnswers
		
	def IsRetired(self) -> bool:
		"""Returns a bool containing the isRetired value."""
		return self._isRetired
		