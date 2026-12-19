from core.types import ConstrainedBoolean, ConstrainedIdentifier, ConstrainedInteger, ConstrainedString 
from core.exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier
from . import QuestionnaireQuestion


class QuestionAnswer(IsModellable, HasIdentifier):
	def __init__(self,
				 identifier:ConstrainedIdentifier,
				 question:QuestionnaireQuestion,
				 answerOrder:ConstrainedInteger,
				 answerText:ConstrainedString,
				 answerScore:ConstrainedInteger,
				 isRetired:ConstrainedBoolean) -> None:
		"""Defines the model for the QuestionAnswer class.
		Args:
			identifier (ConstrainedInteger) - Sets the value of the identifier property field.
			question (ConstrainedInteger) - Sets the value of the Question property field.
			answerOrder (ConstrainedInteger) - Sets the value of the AnswerOrder property field.
			answerText (ConstrainedString) - Sets the value of the AnswerText property field.
			answerScore (ConstrainedInteger) - Sets the value of the AnswerScore property field.
			isRetired (ConstrainedBoolean) - Sets the value of the IsRetired property field."""
		
		HasIdentifier.__init__(self, identifier)
		
		self.__question = question
		self.__answerOrder = answerOrder
		self.__answerText = answerText
		self.__answerScore = answerScore
		self.__isRetired = isRetired
	
	
	@property
	def Question(self) -> QuestionnaireQuestion:
		"""Returns the Question that this answer belongs to."""
		return self.__question
	@Question.setter
	def Question(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AnswerOrder(self) -> ConstrainedInteger:
		"""Returns the order of the current answer within the overarching set."""
		return self.__answerOrder
	@AnswerOrder.setter
	def AnswerOrder(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AnswerText(self) -> ConstrainedString:
		"""Returns the ->  value stored in the _answerText field."""
		return self.__answerText
	@AnswerText.setter
	def AnswerText(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AnswerScore(self) -> ConstrainedInteger:
		"""Returns the )  value stored in the _answerScore field."""
		return self.__answerScore
	@AnswerScore.setter
	def AnswerScore(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def IsRetired(self) -> ConstrainedBoolean:
		"""Returns the ->  value stored in the _isRetired field."""
		return self.__isRetired
	@IsRetired.setter
	def IsRetired(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	