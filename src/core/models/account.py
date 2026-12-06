from datetime import datetime


class Account:
	"""The account model defines the base requirement for all accounts within the domain."""
	def __init__(self, 
				 accountID:int, 
				 userName:str, 
				 passwordHash:str, 
				 role:str, 
				 opened:datetime, 
				 closed:datetime | None = None):
		"""Creates the account with the given properties.
		Args:
			accountID (int): This is the primary key for the given record.
			userName (str): The userName used to log in to the system.
			passwordHash (str): The password hash that the user's login attempt must be tested against.
			role (str): The role of the user (admin, doctor, patient).
			opened (datetime): The date and time the account was opened.
			closed (datetime | None): The date and time the account was closed."""
		self._accountID = accountID
		self._userName = userName
		self._passwordHash = passwordHash
		self._role = role
		self._opened = opened
		self._closed = closed
	
	@property
	def AccountID(self) -> int:
		"""This is the account ID for the current record."""
		return self._accountID
	
	@property
	def UserName(self) -> str:
		"""This is the username for the account. It will be used to log in to the system."""
		return self._userName
	
	@property
	def PasswordHash(self) -> str:
		"""This is the encrypted password. Testing against this should be achieved using the password hashing routine of the login service."""
		return self._passwordHash
	
	@property
	def Role(self) -> str:
		"""This is the role of the current user and determines the level of access they have to the rest of the system. Typically, this is limited to:
		- admin - The administrator role.
		- doctor - The key clinical role. The doctor role will allow the addition of patient enrollment for questionnaires, etc.
		- patient - The patient role provides an entry point for specific patients to take pain tests.
		Returns:
			Returns a string containing the user's role."""
		return self._role
	
	@property
	def Opened(self) -> datetime:
		"""The date and time the current account was opened.
		Returns:
			Returns a date and time that the account was opened.
		"""
		return self._opened
	
	@property
	def Closed(self) -> datetime | None:
		"""The date and time the current account was closed.
		Returns:
			Returns a date and time that the account was closed.
		"""
		return self._closed
