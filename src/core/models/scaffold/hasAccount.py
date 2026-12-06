from  .isAccountable import IsAccountable
from ..account import Account

from ...exceptions import ModelException, ExceptionMessage


class HasAccount(IsAccountable):
	
	def __init__(self, account:Account | None) -> None:
		if account is not None and not isinstance(account, Account):
			raise ModelException.ExpectedConstrainedType(ExceptionMessage.EXPECTED_CONSTRAINED_TYPE)
		self.__userAccount = account
	
	@property
	def UserAccount(self) -> Account | None:
		return self.__userAccount
	@UserAccount.setter
	def UserAccount(self, value) -> None:
		"""A null setter to deliberately sabotage the process of setting values."""
		raise ModelException.ImmutableValueException(ExceptionMessage.VALUE_IS_IMMUTABLE)
