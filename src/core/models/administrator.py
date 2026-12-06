"""
administrator.py

Provides a static model for use as the Administrator model.
"""


from ..types import ConstrainedInteger, ConstrainedString
from ..exceptions import ModelException, ExceptionMessage


##	The Administrator model...
class Administrator:
	"""Defines the Administrator model for database access.
	administratorID (ConstrainedInteger): The primary key, defined by the database or factory prior to save.
	forename (ConstrainedString): The forename of the administrator.
	surname (ConstrainedString): The surname of the administrator.
	account (Account): The related administrator account.
	token (object): A validation token, passed to ensure that only the responsbile factory is creating the object.
	"""
	def __init__(self, 
				 administratorID:ConstrainedInteger, 
				 forename:ConstrainedString, 
				 surname:ConstrainedString, 
				 account:Account | None = None):
		
		if administratorID is None or not isinstance(administratorID, ConstrainedInteger):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if forename is None or not isinstance(forename, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if surname is None or not isinstance(surname, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if account is not None and not isinstance(account, Account):
			raise ModelException.ExpectedAccountType(ExceptionMessage.EXPECTED_ACCOUNT_TYPE)
		
		self.__administratorID = administratorID
		self.__forename = forename
		self.__surname = surname
		self.__account = account
	
	@property
	def AdministratorID(self) -> ConstrainedInteger:
		"""Returns the ConstrainedInteger value stored in the _administratorID field."""
		return self.__administratorID
	@AdministratorID.setter
	def AdministratorID(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Forename(self) -> ConstrainedString:
		"""Returns the ConstrainedString value stored in the _forename field."""
		return self.__forename
	@Forename.setter
	def Forename(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Surname(self) -> ConstrainedString:
		"""Returns the ConstrainedString value stored in the _surname field."""
		return self.__surname
	@Surname.setter
	def Surname(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Account(self) -> Account | None:
		"""Returns the account associated with this administrator."""
		return self.__account
	@Account.setter
	def Account(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	