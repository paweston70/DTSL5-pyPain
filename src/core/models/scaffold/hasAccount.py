from .isAccountable import IsAccountable

class HasAccount(IsAccountable):
	
	"""Provides coverage for any accounts in other objects."""
	def __init__(self, account) -> None:
		self._account = account
		
	@property
	def Account(self) -> Account:
		"""Returns the account object for the child class."""
		return self._account
	
