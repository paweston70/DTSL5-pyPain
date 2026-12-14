"""
account.py

Provides coverage for the Account model. This class will usually be linked to a specific user class.
"""

from ...core.types import ConstrainedIdentifier, ConstrainedString, ConstrainedInteger, ConstrainedDateTime
from ...core.models import Account

from ...exceptions import ModelException, ExceptionMessage
from ...core.configuration import Configuration

from .scaffold.isFactoriable import IsFactoriable


class AccountFactory(IsFactoriable[Account]):
	"""The account model defines the base requirement for all accounts within the domain."""
	
	
	#	Constant definitions...
	
	ACCOUNT_ID_KEY: Final[str] = "AccountID"
	USERNAME_KEY: Final[str] = "Username"
	PASSWORDHASH_KEY: Final[str] = "PasswordHash"
	OPENED_KEY: Final[str] = "Opened"
	CLOSED_KEY: Final[str] = "Closed"
	
	
	@classmethod
	def CreateModel(cls, record:Configuration.DataRecord) -> FactoryResponse[Account]:
		try:
			accountid = str(record.get(ACCOUNTID_KEY))
			accountid_
		except Exception as ex:
			pass
		try:
			username = str(record.get(USERNAME_KEY))
			username_
		except Exception as ex:
			pass
		try:
			passwordhash = str(record.get(PASSWORDHASH_KEY))
			passwordhash_
		except Exception as ex:
			pass
		try:
			opened = str(record.get(OPENED_KEY))
			opened_
		except Exception as ex:
			pass
		try:
			closed = str(record.get(CLOSED_KEY))
			closed_
		except Exception as ex:
			pass
			
			
	@classmethod
	def CreateModels(cls, record:Configuration.DataRecordSet) -> FactoryResponse[Account]:
		pass
	
	
	def ParseValue