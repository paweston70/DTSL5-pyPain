from abc import ABC, abstractmethod

from .. import Account

class IsAccountable(ABC):
	
	@property
	@abstractmethod
	def Account(self) -> Account:
		"""Identifies the user's abstract account."""
		pass
