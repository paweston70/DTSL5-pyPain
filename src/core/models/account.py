"""
account.py

Provides coverage for the Account model. This class will usually be linked to a specific user class.
"""


from core.types import ConstrainedIdentifier, ConstrainedString, ConstrainedDateTime
from core.exceptions import ModelException, ExceptionMessage

from .scaffold import IsModellable, HasIdentifier


class Account(IsModellable, HasIdentifier):
	"""The account model defines the base requirement for all accounts within the domain."""
	
	#	Constructor...
	
	def __init__(self, 
				 identifier:ConstrainedIdentifier,
				 userName:ConstrainedString, 
				 passwordHash:ConstrainedString, 
				 opened:ConstrainedDateTime, 
				 closed:ConstrainedDateTime) -> None:
		"""Creates the account with the given properties.
		Args:
			identifier (ConstrainedIdentifier): This is the primary key for the given record.
			userName (ConstrainedString): The userName used to log in to the system.
			passwordHash (ConstrainedString): The password hash that the user's login attempt must be tested against.
			opened (ConstrainedDateTime): The date and time the account was opened.
			closed (ConstrainedDateTime): The date and time the account was closed."""
		
		HasIdentifier.__init__(self, id=identifier)
				
		#	Validation...
		
		if not isinstance(userName, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(passwordHash, ConstrainedString):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(opened, ConstrainedDateTime):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		if not isinstance(closed, ConstrainedDateTime):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		#	Assignment...
		
		self.__userName = userName
		self.__passwordHash = passwordHash
		self.__opened = opened
		self.__closed = closed
	
	
	##	Properties...
	
	
	@property
	def UserName(self) -> ConstrainedString:
		return self.__userName
	@UserName.setter
	def UserName(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def PasswordHash(self) -> ConstrainedString:
		return self.__passwordHash
	@PasswordHash.setter
	def PasswordHash(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Opened(self) -> ConstrainedDateTime:
		return self.__opened
	@Opened.setter
	def Opened(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
	@property
	def Closed(self) -> ConstrainedDateTime:
		return self.__closed
	@Closed.setter
	def Closed(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
	
