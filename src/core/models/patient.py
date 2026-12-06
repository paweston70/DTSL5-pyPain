from .account import Account
from datetime import datetime


class Patient:
	"""This model defines the structure of Patient data elements."""
	def __init__(self, 
				 patientID:int,  
				 hospitalNumber:str,  
				 forename:str,  
				 surname:str,  
				 dateOfBirth:datetime | None,  
				 addressNumber:str,  
				 addressStreet:str,  
				 addressDistrict:str,  
				 addressTown:str,  
				 addressCounty:str,  
				 addressPostcode:str,  
				 phone1:str,  
				 phone2:str,  
				 email :str,  
				 account:Account):
		self._patientID = patientID
		self._hospitalNumber = hospitalNumber
		self._forename = forename
		self._surname = surname
		self._dateOfBirth = dateOfBirth
		self._addressNumber = addressNumber
		self._addressStreet = addressStreet
		self._addressDistrict = addressDistrict
		self._addressTown = addressTown
		self._addressCounty = addressCounty
		self._addressPostcode = addressPostcode
		self._phone1 = phone1
		self._phone2 = phone2
		self._email  = email 
		self._account = account
	
	@property
	def PatientID(self) -> int:
		"""Provides the PatientID for the current model.
		Returns:
			Returns a int containing the value."""
		return self._patientID
	
	@property
	def HospitalNumber(self) -> str:
		"""Provides the HospitalNumber for the current model.
		Returns:
			Returns a str containing the value."""
		return self._hospitalNumber
	
	@property
	def Forename(self) -> str:
		"""Provides the Forename for the current model.
		Returns:
			Returns a str containing the value."""
		return self._forename
	
	@property
	def Surname(self) -> str:
		"""Provides the Surname for the current model.
		Returns:
			Returns a str containing the value."""
		return self._surname
	
	@property
	def DateOfBirth(self) -> str:
		"""Provides the DateOfBirth for the current model.
		Returns:
			Returns a str containing the value."""
		return self._dateOfBirth
	
	@property
	def AddressNumber(self) -> str:
		"""Provides the AddressNumber for the current model.
		Returns:
			Returns a str containing the value."""
		return self._addressNumber
	
	@property
	def AddressStreet(self) -> str:
		"""Provides the AddressStreet for the current model.
		Returns:
			Returns a str containing the value."""
		return self._addressStreet
	
	@property
	def AddressDistrict(self) -> str:
		"""Provides the AddressDistrict for the current model.
		Returns:
			Returns a str containing the value."""
		return self._addressDistrict
	
	@property
	def AddressTown(self) -> str:
		"""Provides the AddressTown for the current model.
		Returns:
			Returns a str containing the value."""
		return self._addressTown
	
	@property
	def AddressCounty(self) -> str:
		"""Provides the AddressCounty for the current model.
		Returns:
			Returns a str containing the value."""
		return self._addressCounty
	
	@property
	def AddressPostcode(self) -> str:
		"""Provides the AddressPostcode for the current model.
		Returns:
			Returns a str containing the value."""
		return self._addressPostcode
	
	@property
	def Phone1(self) -> str:
		"""Provides the Phone1 for the current model.
		Returns:
			Returns a str containing the value."""
		return self._phone1
	
	@property
	def Phone2(self) -> str:
		"""Provides the Phone2 for the current model.
		Returns:
			Returns a str containing the value."""
		return self._phone2
	
	@property
	def Email (self) -> str:
		"""Provides the Email  for the current model.
		Returns:
			Returns a str containing the value."""
		return self._email 
	
	@property
	def Account(self) -> Account:
		"""Provides the Account for the current model.
		Returns:
			Returns a Account containing the value."""
		return self._account
