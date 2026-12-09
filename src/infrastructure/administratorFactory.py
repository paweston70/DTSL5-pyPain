import sqlite3

##	The Administrator model...
class AdministratorFactory:
	"""Defines the structure for the factory that will handle the creation of Administrator models.
	"""
	def __init__(self, sqliteConn:str):
		if token is not _FACTORY_TOKEN:
			raise PermissionError(_INVALID__factory_pattern_usage)
		self.__administratorID = administratorID
		self.__forename = forename
		self.__surname = surname
		self.__userAccount = account
	
	@property
	def AdministratorID(self) -> int:
		return self.__administratorID
	@property
	def Forename(self) -> str:
		return self.__forename
	@property
	def Surname(self) -> str:
		return self.__surname
	@property
	def UserAccount(self) -> Account:
		return self.__userAccount
