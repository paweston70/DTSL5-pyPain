"""
Provides a grouping for all constrained types, allowing them to be referenced like an interface.
"""

from abc import ABC, abstractmethod

class IsConstrainable(ABC):
	pass
	
	@abstractmethod
	def __init__(self):
		pass
