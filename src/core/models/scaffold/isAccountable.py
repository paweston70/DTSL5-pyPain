from abc import ABC, abstractmethod


class IsAccountable(ABC):
	"""Defines an attempt at an interface."""
	@property
	@abstractmethod
	def account(self):
		"""Enforces the requirement for this particular enforcement."""
		pass