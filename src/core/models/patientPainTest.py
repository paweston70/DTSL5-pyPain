from core.types import ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, ConstrainedDateTime, ConstrainedHospitalNumber
from core.exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier
from . import Patient, Clinician, Questionnaire


class PatientPainTest(IsModellable, HasIdentifier):
	"""This model defines the structure of Patient Test elements - tests that are undertaken by a patient.
	Args:
		painTestID (ConstrainedInteger) - Provides the ConstrainedInteger value for the PainTestID property.
		questionnaireID (ConstrainedInteger) - Provides the ConstrainedInteger value for the QuestionnaireID property.
		patientID (ConstrainedInteger) - Provides the ConstrainedInteger value for the PatientID property.
		whenTestTaken (ConstrainedDateTime) - Provides the ConstrainedDateTime value for the WhenTestTaken property.
		requestedByID (ConstrainedInteger) - Provides the ConstrainedInteger value for the RequestedByID property.
	"""
	def __init__(self, 
				 painTestID:ConstrainedIdentifier,
				 questionnaire:Questionnaire,
				 patient:Patient,
				 whenTestTaken:ConstrainedDateTime,
				 requestedBy:Clinician):
		"""Defines the base PatientPainTest model based on the supplied values."""
		
		HasIdentifier.__init__(self, painTestId)
		
		if not isinstance(questionnaire, Questionnaire):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(patient, Patient):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(whenTestTaken, ConstrainedDateTime):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(requestedBy, Clinician):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__painTestID = painTestID
		self.__questionnaireID = questionnaireID
		self.__patientID = patientID
		self.__whenTestTaken = whenTestTaken
		self.__requestedByID = requestedByID
		
		HasIdentifier.__init__(self, painTestID)
	
	
	@property
	def Patient(self) -> Patient:
		"""Returns the PatientID value of the model.
		Returns:
			Returns an ConstrainedInteger containing the PatientID value."""
		self.__patientID
	@Patient.setter
	def patient(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Questionnaire(self) -> Questionnaire:
		"""Returns the PatientID value of the model.
		Returns:
			Returns an ConstrainedInteger containing the PatientID value."""
		self.__questionnaire
	@Questionnaire.setter
	def questionnaire(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def WhenTestTaken(self) -> ConstrainedDateTime:
		"""Returns the WhenTestTaken value of the model.
		Returns:
			Returns an dat containing the WhenTestTaken value.etime"""
		self.__whenTestTaken
	@WhenTestTaken.setter
	def whenTestTaken(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def RequestedBy(self) -> Clinician:
		"""Returns the RequestedByID value of the model.
		Returns:
			Returns an ConstrainedInteger containing the RequestedByID value."""
		self.__requestedByID
	@RequestedBy.setter
	def requestedBy(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)