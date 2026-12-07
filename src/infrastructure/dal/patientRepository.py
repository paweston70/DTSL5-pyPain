from ...types import ConstrianedBoolean, ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, ConstrainedDateTime, ConstrainedHospitalNumber
from ...exceptions import ModelException, ExceptionMessage
from .scaffold import HasIdentifier, HasAccount
from .account import Account



class PatientRepository(HasIdentifier, HasAccount):
	"""This model defines the structure of Patient data elements."""
	
	
	##	Constructors...
	
	
	def __init__(self, 
				 patientID:Constrainedentifier, 
				 hospitalNumber:ConstrainedHospitalNumber, 
				 forename:ConstrainedString, 
				 surname:ConstrainedString, 
				 dateOfBirth:ConstrainedDateTime, 
				 addressNumber:ConstrainedString, 
				 addressStreet:ConstrainedString, 
				 addressDistrict:ConstrainedString, 
				 addressTown:ConstrainedString, 
				 addressCounty:ConstrainedString, 
				 addressPostcode:ConstrainedString, 
				 phone1:ConstrainedString, 
				 phone2:ConstrainedString, 
				 email:ConstrainedString, 
				 account:Account):
		
		HasIdentifier.__init__(self, patientID)
		UserAccount.__init__(self, account)
		
		if not isinstance(hospitalNumber, ConstrainedHospitalNumber):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(forename, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(surname, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(dateOfBirth, ConstrainedDateTime ):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(addressNumber, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(addressStreet, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(addressDistrict, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(addressTown, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(addressCounty, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(addressPostcode, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(phone1, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(phone2, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(email, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__hospitalNumber = hospitalNumber
		self.__forename = forename
		self.__surname = surname
		self.__dateOfBirth = dateOfBirth
		self.__addressNumber = addressNumber
		self.__addressStreet = addressStreet
		self.__addressDistrict = addressDistrict
		self.__addressTown = addressTown
		self.__addressCounty = addressCounty
		self.__addressPostcode = addressPostcode
		self.__phone1 = phone1
		self.__phone2 = phone2
		self.__email  = email 
	
	
	##	Properties...
	
	
	@property
	def HospitalNumber(self) -> ConstrainedHospitalNumber:
		"""Provides the HospitalNumber for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__hospitalNumber
	@HospitalNumber.setter
	def HospitalNumber(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Forename(self) -> ConstrainedString:
		"""Provides the Forename for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__forename
	@Forename.setter
	def Forename(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Surname(self) -> ConstrainedString:
		"""Provides the Surname for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__surname
	@Surname.setter
	def Surname(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def DateOfBirth(self) -> ConstrainedDateTime:
		"""Provides the DateOfBirth for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__dateOfBirth
	@DateOfBirth.setter
	def DateOfBirth(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AddressNumber(self) -> ConstrainedString:
		"""Provides the AddressNumber for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__addressNumber
	@AddressNumber.setter
	def AddressNumber(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AddressStreet(self) -> ConstrainedString:
		"""Provides the AddressStreet for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__addressStreet
	@AddressStreet.setter
	def AddressStreet(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AddressDistrict(self) -> ConstrainedString:
		"""Provides the AddressDistrict for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__addressDistrict
	@AddressDistrict.setter
	def AddressDistrict(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AddressTown(self) -> ConstrainedString:
		"""Provides the AddressTown for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__addressTown
	@AddressTown.setter
	def AddressTown(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AddressCounty(self) -> ConstrainedString:
		"""Provides the AddressCounty for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__addressCounty
	@AddressCounty.setter
	def AddressCounty(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def AddressPostcode(self) -> ConstrainedString:
		"""Provides the AddressPostcode for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__addressPostcode
	@AddressPostcode.setter
	def AddressPostcode(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Phone1(self) -> ConstrainedString:
		"""Provides the Phone1 for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__phone1
	@Phone1.setter
	def Phone1(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Phone2(self) -> ConstrainedString:
		"""Provides the Phone2 for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__phone2
	@Phone2.setter
	def Phone2(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Email (self) -> ConstrainedString:
		"""Provides the Email  for the current model.
		Returns:
			Returns a ConstrainedString containing the value."""
		return self.__email 
	@Email .setter
	def Email (self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
