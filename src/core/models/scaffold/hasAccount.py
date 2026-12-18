from  .isAccountable import IsAccountable

from core.exceptions import ModelException, ExceptionMessage
from core.types import ConstrainedString, ConstrainedDateTime

from .. import Account


class HasAccount(IsAccountable):
	
	
	##	Constructor...
	
	
	def __init__(self,  account:Account) -> None:
		
		#	Validation...
		if not isinstance(account, Account):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		
		#	Assignment...
		self.__account = account
	
	
	##	Properties...
	
	
	@property
	def Account(self) -> Account:
		return self.__account
	@Account.setter
	def Account(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
