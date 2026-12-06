from abc import ABC, abstractmethod

from ..account import Account

class IsAccountable(ABC):
	
	@property
	@abstractmethod
	def UserAccount(self) -> Account:
		"""Identifies the user's abstract account."""
		pass
