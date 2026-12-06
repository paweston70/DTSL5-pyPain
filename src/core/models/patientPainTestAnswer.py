class PatientPainTestAnswer:
	def __init__(self, 
				 painTestID:int,
				 answerID:int,
				 selectedValue:int,
				 responseText:str):
		"""Defines the model for PatientPainTestAnswer based on the given values.
		Args:
			painTestID (int) - Sets the PainTestID value.
			answerID (int) - Sets the AnswerID value.
			selectedValue (int) - Sets the SelectedValue value.
			responseText (str) - Sets the ResponseText value."""
		self._painTestID = painTestID
		self._answerID = answerID
		self._selectedValue = selectedValue
		self._responseText = responseText
	
	@property
	def PainTestID(self) -> int:
		"""Returns an int containing the painTestID value."""
		return self._painTestID
	
	@property
	def AnswerID(self) -> int:
		"""Returns an int containing the answerID value."""
		return self._answerID
	
	@property
	def SelectedValue(self) -> int:
		"""Returns an int containing the selectedValue value."""
		return self._selectedValue
	
	@property
	def ResponseText(self) -> str:
		"""Returns an str containing the responseText value."""
		return self._responseText
