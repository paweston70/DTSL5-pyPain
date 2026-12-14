import pytest
from datetime import datetime, time, date, timezone, tzinfo

from core.types import ConstrainedDateTime
from core.types.scaffold import IsConstrainable
from core.exceptions.domainExceptions import ConstrainedTypeException



def test_date_to_ConstrainedDateTime():
	#	date only (no attributes)...
	testValue = date(2026, 12, 13)
	testConcrete = ConstrainedDateTime(testValue)
	assert isinstance(testConcrete, IsConstrainable)

def test_datetime_to_ConstrainedDateTime():
	#	datetime only (no attributes)...
	testValue = datetime(2026, 12, 13, 14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue)
	assert isinstance(testConcrete, IsConstrainable)

def test_time_to_ConstrainedDateTime():
	#	time only (no attributes)...
	testValue = time(14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue)
	assert isinstance(testConcrete, ConstrainedDateTime)

def test_str_to_ConstrainedDateTime():
	#	str only (no attributes)...
	testValue = "2026-12-13T14:00:25Z"
	retValue  = datetime(2026, 12, 13, 14, 0, 25, tzinfo=timezone.utc)
	testConcrete = ConstrainedDateTime(testValue)
	assert testConcrete.Value == retValue

def test_None_to_ConstrainedDateTime():
	#	None only (no attributes)...
	testValue = None
	testConcrete = ConstrainedDateTime(testValue)
	assert testConcrete.Value == testValue


def test_TestWithAValueAndRequired():	
	#	1. Test with a value and required...
	testValue = datetime(2026, 12, 13, 14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue, required=True)
	assert isinstance(testConcrete, ConstrainedDateTime)
	
def test_TestWithoutAValueAndRequired():		
	#	2. Test without a value and required...
	testValue = None
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedDateTime(testValue, required=True)
	
def test_TestWithAValueAndNotRequired():		
	#	3. Test with a value and not required...
	testValue = datetime(2026, 12, 13, 14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue, required=False)
	assert isinstance(testConcrete, ConstrainedDateTime)
	
def test_TestWithoutAValueAndNotRequired():		
	#	4. Test without a value and not required...
	testValue = None
	testConcrete = ConstrainedDateTime(testValue, required=False)
	assert isinstance(testConcrete, ConstrainedDateTime)


def test_TestGoodMinValue():		
	#	1. Test good min value...
	minValue  = datetime(2026, 12, 13, 0, 0, 0)
	maxValue  = datetime(2026, 12, 13, 20, 0, 0)
	testValue = datetime(2026, 12, 13, 14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue, minimum=minValue)
	assert isinstance(testConcrete, ConstrainedDateTime)
def test_TestGoodMaxValue():		
	#	2. Test good max value...
	minValue  = datetime(2026, 12, 13, 0, 0, 0)
	maxValue  = datetime(2026, 12, 13, 20, 0, 0)
	testValue = datetime(2026, 12, 13, 14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue, maximum=maxValue)
	assert isinstance(testConcrete, ConstrainedDateTime)
def test_TestGoodMinAndMaxValue():		
	#	3. Test good min and max value...
	minValue  = datetime(2026, 12, 13, 0, 0, 0)
	maxValue  = datetime(2026, 12, 13, 20, 0, 0)
	testValue = datetime(2026, 12, 13, 14, 0, 25)
	testConcrete = ConstrainedDateTime(testValue, minimum=minValue, maximum=maxValue)
	assert isinstance(testConcrete, ConstrainedDateTime)
	
def test_TestBadMinMaxValues():		
	#	4. Test bad min max values...
	minValue  = datetime(2026, 12, 15, 0, 0, 0)
	maxValue  = datetime(2026, 12, 13, 20, 0, 0)
	testValue = datetime(2026, 12, 14, 14, 0, 25)
	with pytest.raises(ConstrainedTypeException.InvalidAttributeArgument):
		testConcrete = ConstrainedDateTime(testValue, minimum=minValue, maximum=maxValue)
def test_LessThanMinValue():			
	#	5. Less than min value...
	minValue  = datetime(2026, 12, 15, 0, 0, 0)
	maxValue  = datetime(2026, 12, 13, 20, 0, 0)
	testValue = datetime(2026, 12, 14, 14, 0, 25)
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedDateTime(testValue, minimum=minValue)
def test_GreaterThanMaxValue():			
	#	6. Greater than max value...
	minValue  = datetime(2026, 12, 15, 0, 0, 0)
	maxValue  = datetime(2026, 12, 13, 20, 0, 0)
	testValue = datetime(2026, 12, 14, 14, 0, 25)
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedDateTime(testValue,maximum=maxValue)
	