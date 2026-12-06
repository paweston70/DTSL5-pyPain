from datetime import datetime


class PatientPainTest:
	"""This model defines the structure of Patient Test elements - tests that are undertaken by a patient.
	Args:
		painTestID (int) - Provides the int value for the PainTestID property.
		questionnaireID (int) - Provides the int value for the QuestionnaireID property.
		patientID (int) - Provides the int value for the PatientID property.
		whenTestTaken (datetime) - Provides the datetime value for the WhenTestTaken property.
		requestedByID (int) - Provides the int value for the RequestedByID property.
	"""
	def __init__(self, 
				 painTestID:int,
				 questionnaireID:int,
				 patientID:int,
				 whenTestTaken:datetime,
				 requestedByID:int):
		"""Defines the base PatientPainTest model based on the supplied values."""
		self._painTestID = painTestID
		self._questionnaireID = questionnaireID
		self._patientID = patientID
		self._whenTestTaken = whenTestTaken
		self._requestedByID = requestedByID
	
	@property
	def PainTestID(self) -> int:
		"""Returns the PainTestID value of the model.
		Returns:
			Returns an int containing the PainTestID value."""
		self._painTestID
	
	@property
	def QuestionnaireID(self) -> int:
		"""Returns the QuestionnaireID value of the model.
		Returns:
			Returns an int containing the QuestionnaireID value."""
		self._questionnaireID
	
	@property
	def PatientID(self) -> int:
		"""Returns the PatientID value of the model.
		Returns:
			Returns an int containing the PatientID value."""
		self._patientID
	
	@property
	def WhenTestTaken(self) -> datetime:
		"""Returns the WhenTestTaken value of the model.
		Returns:
			Returns an dat containing the WhenTestTaken value.etime"""
		self._whenTestTaken
	
	@property
	def RequestedByID(self) -> int:
		"""Returns the RequestedByID value of the model.
		Returns:
			Returns an int containing the RequestedByID value."""
		self._requestedByID
