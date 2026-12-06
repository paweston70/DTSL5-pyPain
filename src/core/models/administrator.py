from scaffold.hasAccount import Account

##	The Administrator model...
class Administrator:
	"""Defines the Administrator model for database access.
	administratorID (int): The primary key, defined by the database or factory prior to save.
	forename (str): The forename of the administrator.
	surname (str): The surname of the administrator.
	account (Account): The related administrator account.
	token (object): A validation token, passed to ensure that only the responsbile factory is creating the object.
	"""
	def __init__(self, administratorID:int, forename:str, surname:str, account:Account, token:object):
		self._administratorID = administratorID
		self._forename = forename
		self._surname = surname
		super(account)
	
	@property
	def AdministratorID(self) -> int:
		"""Returns the int value stored in the _administratorID field."""
		return self._administratorID
		
	@property
	def Forename(self) -> str:
		"""Returns the str value stored in the _forename field."""
		return self._forename
		
	@property
	def Surname(self) -> str:
		"""Returns the str value stored in the _surname field."""
		return self._surname
		