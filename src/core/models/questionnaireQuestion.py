from core.types import ConstrainedBoolean, ConstrainedDateTime, ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, ConstrainedHospitalNumber
from core.exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier
from . import Account, QuestionType, ScoringCategory, Questionnaire


class QuestionnaireQuestion(IsModellable, HasIdentifier):
	"""An individual question from the given questionnaire"""
	
	##	Constructors...
	
	def __init__(self,
				 questionID:ConstrainedIdentifier,
				 questionnaire:Questionnaire,
				 questionOrder:ConstrainedInteger,
				 question:ConstrainedString,
				 questionType:QuestionType,
				 scoringCategory:ScoringCategory,
				 randomiseAnswers:ConstrainedBoolean,
				 isRetired:ConstrainedBoolean) -> None:
		"""Defines a QuestionnaireQuestion object based on the supplied values.
		Args:
			questionID (ConstrainedIdentifier) - Provides the ConstrainedInteger value for the QuestionID property.
			questionnaireID (Questionnaire) - The questionnaire that this question belongs to.
			questionOrder (ConstrainedInteger) - Provides the ConstrainedInteger value for the QuestionOrder property.
			question (ConstrainedString) - Provides the ConstrainedString value for the Question property.
			QuestionType (QuestionType) - Provides the ConstrainedInteger value for the QuestionType property.
			scoringCategory (ConstrainedInteger) - Provides the ConstrainedInteger value for the ScoringCategory property.
			randomiseAnswers (ConstrainedBoolean) - Provides the ConstrainedBoolean value for the RandomiseAnswers property.
			isRetired (ConstrainedBoolean) - Provides the ConstrainedBoolean value for the IsRetired property.
		"""
		
		HasIdentifier.__init__(self, questionID)
		
		self.__questionnaire = questionnaire
		self.__questionOrder = questionOrder
		self.__question = question
		self.__questionType = questionType
		self.__scoringCategory = scoringCategory
		self.__randomiseAnswers = randomiseAnswers
		self.__isRetired = isRetired
	
	
	##	Properties...
	
	
	@property
	def Questionnaire(self) -> Questionnaire:
		"""Returns a ConstrainedInteger containing the questionnaire value."""
		return self.__questionnaireID
	@Questionnaire.setter
	def Questionnaire(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property	
	def QuestionOrder(self) -> ConstrainedInteger:
		"""Returns a ConstrainedInteger containing the questionOrder value."""
		return self.__questionOrder
	@QuestionOrder.setter
	def QuestionOrder(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property	
	def Question(self) -> ConstrainedString:
		"""Returns a ConstrainedString containing the question value."""
		return self.__question
	@Question.setter
	def Question(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property	
	def QuestionType(self) -> QuestionType:
		"""Returns a LookupQuestionType based on the QuestionType value."""
		return self.__QuestionType
	@QuestionType.setter
	def QuestionType(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property	
	def ScoringCategory(self) -> ScoringCategory:
		"""Returns a ScoringCategory based on the scoringCategory value."""
		return self.__scoringCategory
	@ScoringCategory.setter
	def ScoringCategory(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property	
	def RandomiseAnswers(self) -> ConstrainedBoolean:
		"""Returns a ConstrainedBoolean containing the randomiseAnswers value."""
		return self.__randomiseAnswers
	@RandomiseAnswers.setter
	def RandomiseAnswers(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property	
	def IsRetired(self) -> ConstrainedBoolean:
		"""Returns a ConstrainedBoolean containing the isRetired value."""
		return self.__isRetired
	@IsRetired.setter
	def IsRetired(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	