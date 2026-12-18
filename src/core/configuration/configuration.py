"""
configuration.py

Provides Final typed restricted constants throughout the types section of the application. This can
be adopted throughout the codebase for all other aspects.
"""

import re

from typing import Final
from datetime import datetime
from collections.abc import Mapping, Sequence


class Configuration:

	##	Hospital number configuration...

	#	Hospital number general regular expression pattern string...
	HOSPITAL_NUMBER_REGEX:   Final[str] = r"^[DJTUX]\d{6}$"
	#	Hospital number compiled pattern storage...
	HOSPITAL_NUMBER_PATTERN: Final[re.Pattern[str]] = re.compile(HOSPITAL_NUMBER_REGEX)
	#	Hospital number maximum length...
	HOSPITAL_NUMBER_LENGTH:  Final[int] = 7
	"""Provides a matched pattern for identifying hospital numbers.
	Semantic meanings:
	- D: Active patient identifier (James Cook/Friarage)
	- J: Active patient identifier (James Cook/Friarage)
	- T: Test numbers, used specifically to test the system
	- U: Unversity Hospitals Tees new identifier format
	- X: Extended or overflow numbers that will be assimilated later (data quality)"""


	##	Date epoch definition...

	#	Date Epoch...
	BASE_DATETIME_EPOCH = datetime(1900, 1, 1)
	
	
	##	Model identifier constants...
	
	#	New record identifier...
	NEW_RECORD_IDENTIFIER: Final[None] = None
	
	
	##	Primitives and dta types...
	
	#	Expected types for data elements...
	type PrimitiveValue = int | str | bool | datetime | None
	#	Data records based on the primitive type...
	type DataRecord = Mapping[str, PrimitiveValue]
	#	Recordsets based on the data records...
	type DataRecordSet = Sequence[DataRecord]
	