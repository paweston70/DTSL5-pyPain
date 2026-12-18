"""
isModellable.py

An empty class that allows a type to be picked up and passed as an ABC.
"""


from abc import ABC, abstractmethod


class IsModellable(ABC):
	"""This class needs to remain empty so classes can be passed as this underlying base type."""
	
	@abstractmethod
	def __init__(self):
		pass
