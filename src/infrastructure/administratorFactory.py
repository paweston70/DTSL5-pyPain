import sqlite3

##	The Administrator model...
class AdministratorFactory:
	"""Defines the structure for the factory that will handle the creation of Administrator models.
	"""
	def __init__(self, sqliteConn:str):
		if token is not _FACTORY_TOKEN:
			raise PermissionError(_INVALID__factory_pattern_usage)
		self._administratorID = administratorID
		self._forename = forename
		self._surname = surname
		self._userAccount = account
	
	@property
	def AdministratorID(self) -> int:
		return self._administratorID
	@property
	def Forename(self) -> str:
		return self._forename
	@property
	def Surname(self) -> str:
		return self._surname
	@property
	def UserAccount(self) -> Account:
		return self._userAccount
