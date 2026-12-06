class QuestionAnswer:
	def __init__(self,
				 answerID:int,
				 questionID:int,
				 answerOrder:int,
				 answerText:str,
				 answerScore:int,
				 isRetired:bool) -> None:
		"""Defines the model for the QuestionAnswer class.
		Args:
			answerID (int) - Sets the value of the AnswerID property field.
			questionID (int) - Sets the value of the QuestionID property field.
			answerOrder (int) - Sets the value of the AnswerOrder property field.
			answerText (str) - Sets the value of the AnswerText property field.
			answerScore (int) - Sets the value of the AnswerScore property field.
			isRetired (bool) - Sets the value of the IsRetired property field."""
		self._answerID = answerID
		self._questionID = questionID
		self._answerOrder = answerOrder
		self._answerText = answerText
		self._answerScore = answerScore
		self._isRetired = isRetired
	
	@property
	def AnswerID(self) -> int:
		"""Returns the int value stored in the _answerID field."""
		return _answerID
	@property
	def QuestionID(self) -> int:
		"""Returns the ->  value stored in the _questionID field."""
		return _questionID
	@property
	def AnswerOrder(self) -> int:
		"""Returns the )  value stored in the _answerOrder field."""
		return _answerOrder
	@property
	def AnswerText(self) -> str:
		"""Returns the ->  value stored in the _answerText field."""
		return _answerText
	@property
	def AnswerScore(self) -> int:
		"""Returns the )  value stored in the _answerScore field."""
		return _answerScore
	@property
	def IsRetired(self) -> bool:
		"""Returns the ->  value stored in the _isRetired field."""
		return _isRetired
