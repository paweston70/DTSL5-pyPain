from ..types import ConstrainedInteger, ConstrainedString
from ..exceptions import ModelException, ExceptionMessage

from .account import Account
from .specialty import Specialty


class Consultant:
	"""The consultant class provides the detail for a clinical staff member who requests patients to complete questionnaires.
	"""
	def __init__(self, 
				 consultantID:ConstrainedInteger, 
				 forename:ConstrainedString, 
				 surname:ConstrainedString, 
				 specialty:Specialty | None = None, 
				 account:Account | None = None):
		"""Builds the class and inserts the required values.
		Args:
			consultantID (ConstrainedInteger): The prime identifier for this object.
			forename (ConstrainedString): The forename of the consultant.
			surname (ConstrainedString): The surname of the consultant.
			specialty (Specialty | None): The specialty of the consultant.
			account (Account | None): The account of the consultant.
		"""
		
		if consultantID is not None and not isinstance(consultantID, ConstrainedInteger):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if forename is not None and not isinstance(forename, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if surname is not None and not isinstance(surname, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if specialty is not None and not isinstance(specialty, Specialty ):
			raise ModelException.ExpectedLookupType(ExceptionMessage.EXPECTED_SPECIALTY_TYPE)
		if account is not None and not isinstance(account, Account ):
			raise ModelException.ExpectedAccountType(ExceptionMessage.EXPECTED_ACCOUNT_TYPE)
		
		self.__consultantID = consultantID
		self.__forename = forename
		self.__surname = surname
		self.__specialty = specialty
		super().__init__(account)
	
	@property
	def ConsultantID(self) -> ConstrainedInteger:
		"""The prime identifier for this object.
		Returns:
			Returns an ConstrainedInteger type, representing the consultant's consultant primary identifier."""
		return self.__consultantID
	@ConsultantID.setter
	def ConsultantID(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Forename(self) -> ConstrainedString:
		"""The forename of the consultant.
		Returns:
			Returns a string type, representing the consultant's forename."""
		return self.__forename
	@Forename.setter
	def Forename(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Surname(self) -> ConstrainedString:
		"""The surname of the consultant.
		Returns:
			Returns a string type, representing the consultant's surname."""
		return self.__surname
	@Surname.setter
	def Surname(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Specialty(self) -> Specialty | None:
		"""The specialty of the consultant.
		Returns:
			Returns a Specialty or None, representing the consultant's specialty."""
		return self.__specialty
	@Specialty.setter
	def Specialty(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	
	@property
	def Account(self) -> Account | None:
		"""The account of the consultant.
		Returns:
			Returns an Account or None, representing the consultant's Account."""
		return self.__Account
	@Account.setter
	def Account(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
