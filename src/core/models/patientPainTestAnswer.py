from core.types import ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, ConstrainedDateTime, ConstrainedHospitalNumber
from core.exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier
from . import PatientPainTest, QuestionAnswer


class PatientPainTestAnswer(IsModellable, HasIdentifier):
	
	##	Constructor...
	
	def __init__(self, 
				 identifier:ConstrainedIdentifier, 
				 painTest:PatientPainTest,
				 answer:QuestionAnswer,
				 selectedValue:ConstrainedInteger,
				 responseText:ConstrainedString):
		"""Defines the model for PatientPainTestAnswer based on the given values.
		Args:
			painTest (ConstrainedInteger) - Sets the PainTest value.
			answer (ConstrainedInteger) - Sets the Answer value.
			selectedValue (ConstrainedInteger) - Sets the SelectedValue value.
			responseText (ConstrainedString) - Sets the ResponseText value."""
		
		HasIdentifier.__init__(self, identifier)
		
		if not isinstance(painTest, PatientPainTest):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(answer, QuestionAnswer):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(selectedValue, ConstrainedInteger):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(responseText, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__painTest = painTest
		self.__answer = answer
		self.__selectedValue = selectedValue
		self.__responseText = responseText
	
	
	##	Properties...
	
	@property
	def PainTest(self) -> PatientPainTest:
		"""Returns an ConstrainedInteger containing the painTest value."""
		return self.__painTest
	@PainTest.setter
	def PainTest(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Answer(self) -> QuestionAnswer:
		"""Returns an ConstrainedInteger containing the answer value."""
		return self.__answer
	@Answer.setter
	def Answer(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def SelectedValue(self) -> ConstrainedInteger:
		"""Returns an ConstrainedInteger containing the selectedValue value."""
		return self.__selectedValue
	@SelectedValue.setter
	def SelectedValue(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def ResponseText(self) -> ConstrainedString:
		"""Returns an ConstrainedString containing the responseText value."""
		return self.__responseText
	@ResponseText.setter
	def ResponseText(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
