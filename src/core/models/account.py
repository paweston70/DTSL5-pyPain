"""
account.py

Provides coverage for the Account model. This class will usually be linked to a specific 
user class.
"""


from ..types import ConstrainedInteger, ConstrainedString, ConstrainedDateTime
from ..exceptions import ModelException, ExceptionMessage


class Account:
	"""The account model defines the base requirement for all accounts within the domain."""
	
	#	Constructor...
	
	def __init__(self, 
				 accountID:ConstrainedInteger, 
				 userName:ConstrainedString, 
				 passwordHash:ConstrainedString, 
				 role:ConstrainedString, 
				 opened:ConstrainedDateTime, 
				 closed:ConstrainedDateTime):
		"""Creates the account with the given properties.
		Args:
			accountID (ConstrainedInteger): This is the primary key for the given record.
			userName (ConstrainedString): The userName used to log in to the system.
			passwordHash (ConstrainedString): The password hash that the user's login attempt must be tested against.
			role (ConstrainedString): The role of the user (admin, doctor, patient).
			opened (ConstrainedDateTime): The date and time the account was opened.
			closed (ConstrainedDateTime): The date and time the account was closed."""
		
		if not isinstance(accountID, ConstrainedInteger):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(userName, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(passwordHash, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(role, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(opened, ConstrainedDateTime):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(closed, ConstrainedDateTime):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		self.__accountID = accountID
		self.__userName = userName
		self.__passwordHash = passwordHash
		self.__role = role
		self.__opened = opened
		self.__closed = closed
	
	
	##	Properties...
	
	@property
	def AccountID(self) -> ConstrainedInteger:
		"""This is the account ID for the current record."""
		return self.__accountID
	@AccountID.setter
	def AccountID(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def UserName(self) -> ConstrainedString:
		"""This is the username for the account. It will be used to log in to the system."""
		return self.__userName
	@UserName.setter
	def UserName(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def PasswordHash(self) -> ConstrainedString:
		"""This is the encrypted password. Testing against this should be achieved using the password hashing routine of the login service."""
		return self.__passwordHash
	@PasswordHash.setter
	def PasswordHash(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Role(self) -> ConstrainedString:
		"""This is the role of the current user and determines the level of access they have to the rest of the system. Typically, this is limited to:
		- admin - The administrator role.
		- doctor - The key clinical role. The doctor role will allow the addition of patient enrollment for questionnaires, etc.
		- patient - The patient role provides an entry point for specific patients to take pain tests.
		Returns:
			Returns a string containing the user's role."""
		return self.__role
	@Role.setter
	def Role(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Opened(self) -> ConstrainedDateTime:
		"""The date and time the current account was opened.
		Returns:
			Returns a date and time that the account was opened.
		"""
		return self.__opened
	@Opened.setter
	def Opened(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Closed(self) -> ConstrainedDateTime:
		"""The date and time the current account was closed.
		Returns:
			Returns a date and time that the account was closed.
		"""
		return self.__closed
	@Closed.setter
	def Closed(self, value) -> None:
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
