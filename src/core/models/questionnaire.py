from ...types import ConstrianedBoolean, ConstrainedDateTime, ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, HospitalNumber
from ...exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier


class Questionnaire(IsModellable, HasIdentifier):
	"""The questionnaire header, providing the definition elements for the given questionnaire.
	"""
	
	##	Constructors...
	
	def __init__(self,
				 questionnaireID:ConstrainedIdentifier,
				 title:ConstrainedString,
				 description:ConstrainedString,
				 association:ConstrainedString,
				 attribution:ConstrainedString,
				 opened:ConstrainedDateTime,
				 closed:ConstrainedDateTime,
				 isDeleted:ConstrainedBoolean):
		"""Defines the Questionnaire object based on the supplied values.
		Args:
			questionnaireID (ConstrainedInteger): Provides the ConstrainedInteger value for the QuestionnaireID property.
			title (ConstrainedString): Provides the ConstrainedString value for the Title property.
			description (ConstrainedString): Provides the ConstrainedString value for the Description property.
			association (ConstrainedString): Provides the ConstrainedString value for the Association property.
			attribution (ConstrainedString): Provides the ConstrainedString value for the Attribution property.
			opened (ConstrainedString): Provides the ConstrainedString value for the Opened property.
			closed (ConstrainedString): Provides the ConstrainedString value for the Closed property.
			isDeleted (ConstrainedBoolean): Provides the ConstrainedBoolean value for the IsDeleted property.
		"""
		
		HasIdentifier.__init__(self, questionnaireID)
		
		if not isinstance(title, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(description, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(association, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(attribution, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(opened, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(closed, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(isDeleted, ConstrainedBoolean):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__title = title
		self.__description = description
		self.__association = association
		self.__attribution = attribution
		self.__opened = opened
		self.__closed = closed
		self.__isDeleted = isDeleted
	
	
	##	Properties...
	
	
	@property
	def QuestionnaireID(self) -> ConstrainedInteger:
		"""Returns the ConstrainedInteger value for the QuestionnaireID property.
		Returns:
			Returns an ConstrainedInteger value containing the questionnaireID field value."""
		return self.__questionnaireID
	@QuestionnaireID.setter
	def QuestionnaireID(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def Title(self) -> ConstrainedString:
		"""Returns the ConstrainedString value for the Title property.
		Returns:
			Returns an ConstrainedString value containing the title field value."""
		return self.__title
	@Title.setter
	def Title(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def Description(self) -> ConstrainedString:
		"""Returns the ConstrainedString value for the Description property.
		Returns:
			Returns an ConstrainedString value containing the description field value."""
		return self.__description
	@Description.setter
	def Description(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def Association(self) -> ConstrainedString:
		"""Returns the ConstrainedString value for the Association property.
		Returns:
			Returns an ConstrainedString value containing the association field value."""
		return self.__association
	@Association.setter
	def Association(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def Attribution(self) -> ConstrainedString:
		"""Returns the ConstrainedString value for the Attribution property.
		Returns:
			Returns an ConstrainedString value containing the attribution field value."""
		return self.__attribution
	@Attribution.setter
	def Attribution(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def Opened(self) -> ConstrainedString:
		"""Returns the ConstrainedString value for the Opened property.
		Returns:
			Returns an ConstrainedString value containing the opened field value."""
		return self.__opened
	@Opened.setter
	def Opened(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def Closed(self) -> ConstrainedString:
		"""Returns the ConstrainedString value for the Closed property.
		Returns:
			Returns an ConstrainedString value containing the closed field value."""
		return self.__closed
	@Closed.setter
	def Closed(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
		
	@property
	def IsDeleted(self) -> ConstrainedBoolean:
		"""Returns the ConstrainedBoolean value for the IsDeleted property.
		Returns:
			Returns an boo value containing the isDeletedl field value."""
		return self.__isDeleted
	@IsDeleted.setter
	def IsDeleted(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
