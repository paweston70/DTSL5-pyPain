"""
account.py

Provides coverage for the Account model. This class will usually be linked to a specific user class.
"""


from ..types import ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, ConstrainedDateTime
from ..exceptions import ModelException, ExceptionMessage

from .scaffold.hasIdentifier import HasIdentifier


class Account(HasIdentifier):
	"""The account model defines the base requirement for all accounts within the domain."""
	
	##	Model fields...
	#	accountID 		(integer):	The ID of the account
	#	userName 		(string):	The username for the account
	#	passwordHash 	(string):	The password hash for the account
	#	role 			(string):	The role of the user
	#	opened 			(datetime):	Date and time the account was opened
	#	closed 			(datetime):	Date and time the account was closed
	
	
	#	Constructor...
	
	def __init__(self, *,
				 accountID:ConstrainedInteger, 
				 userName:ConstrainedString, 
				 passwordHash:ConstrainedString, 
				 role:ConstrainedString, 
				 opened:ConstrainedDateTime, 
				 closed:ConstrainedDateTime) -> None:
		"""Creates the account with the given properties.
		Args:
			accountID (ConstrainedIdentifier): This is the primary key for the given record.
			userName (ConstrainedString): The userName used to log in to the system.
			passwordHash (ConstrainedString): The password hash that the user's login attempt must be tested against.
			role (ConstrainedString): The role of the user (admin, doctor, patient).
			opened (ConstrainedDateTime): The date and time the account was opened.
			closed (ConstrainedDateTime): The date and time the account was closed."""
		
		HasIdentifier.__init__(self, id=accountID)
		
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
		if closed.Value is not None and closed.Value < opened.Value:
			raise ModelException.ValueOutOfBounds(ExceptionMessage.DATETIME_OUT_OF_BOUNDS)
		
		self.__userName = userName
		self.__passwordHash = passwordHash
		self.__role = role
		self.__opened = opened
		self.__closed = closed
	
	
	##	Properties...
	
	@property
	def AccountID(self) -> ConstrainedIdentifier:
		"""This is the account ID for the current record."""
		return self.Identifier
	@AccountID.setter
	def AccountID(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def UserName(self) -> ConstrainedString:
		"""This is the username for the account. It will be used to log in to the system."""
		return self.__userName
	@UserName.setter
	def UserName(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def PasswordHash(self) -> ConstrainedString:
		"""This is the encrypted password. Testing against this should be achieved using the password hashing routine of the login service."""
		return self.__passwordHash
	@PasswordHash.setter
	def PasswordHash(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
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
		"""A null setter to deliberately sabotage the process of setting values."""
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
		"""A null setter to deliberately sabotage the process of setting values."""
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
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
