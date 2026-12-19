from core.types import ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, ConstrainedDateTime, ConstrainedHospitalNumber
from core.exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier
from . import Patient, Clinician, Questionnaire


class PatientPainTest(IsModellable, HasIdentifier):
	"""This model defines the structure of Patient Test elements - tests that are undertaken by a patient.
	Args:
		identifier (ConstrainedInteger) - Provides the ConstrainedInteger value for the identifier property.
		questionnaire (ConstrainedInteger) - Provides the ConstrainedInteger value for the Questionnaire property.
		patientID (ConstrainedInteger) - Provides the ConstrainedInteger value for the PatientID property.
		whenTestTaken (ConstrainedDateTime) - Provides the ConstrainedDateTime value for the WhenTestTaken property.
		requestedBy (ConstrainedInteger) - Provides the ConstrainedInteger value for the RequestedBy property.
	"""
	
	##	Constructor...
	
	def __init__(self, 
				 identifier:ConstrainedIdentifier,
				 questionnaire:Questionnaire,
				 patient:Patient,
				 whenTestTaken:ConstrainedDateTime,
				 requestedBy:Clinician):
		"""Defines the base PatientPainTest model based on the supplied values."""
		
		HasIdentifier.__init__(self, identifier)
		
		if not isinstance(questionnaire, Questionnaire):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(patient, Patient):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(whenTestTaken, ConstrainedDateTime):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(requestedBy, Clinician):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__questionnaire = questionnaire
		self.__patient = patient
		self.__whenTestTaken = whenTestTaken
		self.__requestedBy = requestedBy
	
	
	##	Properties...
	
	@property
	def Patient(self) -> Patient:
		"""Returns the PatientID value of the model.
		Returns:
			Returns an ConstrainedInteger containing the PatientID value."""
		return self.__patient
	@Patient.setter
	def Patient(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Questionnaire(self) -> Questionnaire:
		"""Returns the PatientID value of the model.
		Returns:
			Returns an ConstrainedInteger containing the PatientID value."""
		return self.__questionnaire
	@Questionnaire.setter
	def Questionnaire(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def WhenTestTaken(self) -> ConstrainedDateTime:
		"""Returns the WhenTestTaken value of the model.
		Returns:
			Returns an dat containing the WhenTestTaken value.etime"""
		return self.__whenTestTaken
	@WhenTestTaken.setter
	def WhenTestTaken(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def RequestedBy(self) -> Clinician:
		"""Returns the RequestedBy value of the model.
		Returns:
			Returns an ConstrainedInteger containing the RequestedBy value."""
		return self.__requestedBy
	@RequestedBy.setter
	def RequestedBy(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
