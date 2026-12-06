"""
src/core/exceptions/domainExceptions.py

Provides all relevant exceptions for the current layer of the architectural design. These exceptiions should be scopable to the 
current layer and provide testable checks to other layers.

This module has been structured further, to include a grouping mechanism for related exceptions. This concept will be adopted for
all other similar classes and exception structures.
"""


class ConstrainedTypeException(Exception):
	"""Provides a constrained structure for marrying multiple, related exceptions together."""
	
	class DataColumnOverFlowException(Exception):
		"""Defines an exception for overflowing a data column."""
		pass

	class ColumnValueIsLocked(Exception):
		"""An attempt has been made to change an immutable value."""
		pass

	class InvalidConstrainedAssignment(Exception):
		"""Provides an exception class specifically for constrained types."""
		pass

	class InvalidConstrainedTypeAssignment(Exception):
		"""Provides an exception class specifically for constrained types."""
		pass



class ExceptionMessage:
	"""Centralised messages for exceptions."""
	
	##	Models...
	
	PRIMARY_KEY_REQUIRED = "Model is missing its primary key value."
	
	
	##	Constrained Types...
	
	REQUIRED_CONSTRAINT_FAILED = "This is a required value, None returned."
	EXCEEDED_MINIMUM_RANGE = "The value is outside of the minimum allowable range."
	EXCEEDED_MAXIMUM_RANGE = "The value is outside of the maximum allowable range."
	EXCEEDED_MAXIMUM_SIZE = "The value exceeds the maximum allowable size."
	