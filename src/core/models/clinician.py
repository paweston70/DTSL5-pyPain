from core.types import ConstrainedIdentifier, ConstrainedString
from core.exceptions import ModelException, ExceptionMessage
from .scaffold import IsModellable, HasIdentifier
from . import Account, Specialty


class Clinician(IsModellable, HasIdentifier):
	"""The clinician class provides the detail for a clinical staff member who requests patients to complete questionnaires.
	"""
	def __init__(self, 
				 consultantID:ConstrainedIdentifier, 
				 forename:ConstrainedString, 
				 surname:ConstrainedString, 
				 specialty:Specialty | None = None, 
				 account:Account | None = None):
		"""Builds the class and inserts the required values.
		Args:
			consultantID (ConstrainedInteger): The prime identifier for this object.
			forename (ConstrainedString): The forename of the clinician.
			surname (ConstrainedString): The surname of the clinician.
			specialty (LookupSpecialty | None): The specialty of the clinician.
			account (Account | None): The account of the clinician.
		"""
		
		HasIdentifier.__init__(self, consultantID)
		
		#	Validate the arguments...
		
		if forename is not None and not isinstance(forename, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if surname is not None and not isinstance(surname, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if specialty is not None and not isinstance(specialty, LookupSpecialty ):
			raise ModelException.ExpectedLookupType(ExceptionMessage.EXPECTED_SPECIALTY_TYPE)
		if account is not None and not isinstance(account, Account ):
			raise ModelException.ExpectedAccountType(ExceptionMessage.EXPECTED_ACCOUNT_TYPE)
		
		#	Set the fields...
		
		self.__consultantID = consultantID
		self.__forename = forename
		self.__surname = surname
		self.__specialty = specialty
		self.__account = account
	
	
	##	Properties...
	
	
	@property
	def Forename(self) -> ConstrainedString:
		"""The forename of the clinician.
		Returns:
			Returns a string type, representing the clinician's forename."""
		return self.__forename
	@Forename.setter
	def Forename(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Surname(self) -> ConstrainedString:
		"""The surname of the clinician.
		Returns:
			Returns a string type, representing the clinician's surname."""
		return self.__surname
	@Surname.setter
	def Surname(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Specialty(self) -> Specialty | None:
		"""The specialty of the clinician.
		Returns:
			Returns a Specialty or None, representing the clinician's specialty."""
		return self.__specialty
	@Specialty.setter
	def Specialty(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Account(self) -> Account | None:
		"""The account of the clinician.
		Returns:
			Returns a Account or None, representing the clinician's account."""
		return self.__account
	@Account.setter
	def Account(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
