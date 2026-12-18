import pytest
from datetime import datetime, time, date, timezone, tzinfo

from core.configuration import Configuration
from core.types import ConstrainedBoolean, ConstrainedDateTime, ConstrainedHospitalNumber, ConstrainedIdentifier, ConstrainedInteger, ConstrainedString
from core.types.scaffold import IsConstrainable
from core.exceptions.domainExceptions import ConstrainedTypeException



##	ConstrainedBoolean tests...

def test_True_to_ConstrainedBoolean():
	#	True test...
	testValue = True
	testConcrete = ConstrainedBoolean(testValue)
	assert isinstance(testConcrete, ConstrainedBoolean)

def test_False_to_ConstrainedBoolean():
	#	False test...
	testValue = False
	testConcrete = ConstrainedBoolean(testValue)
	assert isinstance(testConcrete, ConstrainedBoolean)

def test_None_to_ConstrainedBoolean():
	#	None test...
	testValue = None
	testConcrete = ConstrainedBoolean(testValue)
	assert isinstance(testConcrete, ConstrainedBoolean)

def test_RequiredNone_ConstrainedBoolean():
	#	Required test...
	testValue = None
	with pytest.raises(ConstrainedTypeException.ConstraintAssignmentMandatory):
		testConcrete = ConstrainedBoolean(testValue, required=True)

def test_NonValid_to_ConstrainedBoolean():
	#	Non-valid type test...
	testValue = "ABC"
	with pytest.raises(ConstrainedTypeException.InvalidAttributeArgument):
		testConcrete = ConstrainedBoolean(testValue)


##	ConstrainedDateTime tests...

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
	with pytest.raises(ConstrainedTypeException.ConstraintAssignmentMandatory):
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


##	ConstrainedHospitalNumber...

def test_Valid_ConstrainedHospitalNumber():
	#	Is a valid hospital number...
	testValue = "D123456"
	testConcrete = ConstrainedHospitalNumber(testValue)
	assert isinstance(testConcrete, ConstrainedHospitalNumber)

def test_Invalid_ConstrainedHospitalNumber():
	#	Is an invalid hospital number (wrong format and length)...
	testValue = "A123456X"
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedHospitalNumber(testValue)

def test_InvalidType_ConstrainedHospitalNumber():
	#	Is an invalid type though semantically the correct length...
	testValue = 1234567
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedHospitalNumber(testValue)


##	ConstrainedIdentifier...

def test_NewValue_ConstrainedIdentifier():
	#	Passing new record identifier directly to the class...
	testValue = None
	testConcrete = ConstrainedIdentifier(testValue)
	assert isinstance(testConcrete, ConstrainedIdentifier) and testConcrete.IsNewID

def test_int_to_ConstrainedIdentifier():
	#	Passing valid numeric value (> 0)...
	testValue = 1
	testConcrete = ConstrainedIdentifier(testValue)
	assert isinstance(testConcrete, ConstrainedIdentifier)

def test_InvalidType_ConstrainedIdentifier():
	#	Passing valid numeric value (> 0)...
	testValue = "ABC"
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedIdentifier(testValue)


##	ConstrainedInteger...

def test_Valid_ConstrainedInteger():
	#	Test a valid number...
	testValue = 1
	testConcrete = ConstrainedInteger(testValue)
	assert isinstance(testConcrete, ConstrainedInteger)

def test_Invalid_ConstrainedInteger():
	#	Test an invalid type...
	testValue = "abc"
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedInteger(testValue)

def test_goodmin_ConstrainedInteger():
	#	Min value in bounds...
	minValue = 0
	testValue = 1
	testConcrete = ConstrainedInteger(testValue, minimum=minValue)
	assert isinstance(testConcrete, ConstrainedInteger)

def test_badmin_ConstrainedInteger():
	#	Min value out of bounds...
	minValue = 2
	testValue = 1
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedInteger(testValue, minimum=minValue)

def test_goodmax_ConstrainedInteger():
	#	Max value in bounds...
	maxValue = 2
	testValue = 1
	testConcrete = ConstrainedInteger(testValue, maximum=maxValue)
	assert isinstance(testConcrete, ConstrainedInteger)

def test_badmax_ConstrainedInteger():
	#	Max value out of bounds...
	maxValue = 0
	testValue = 1
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedInteger(testValue, maximum=maxValue)

def test_maxmin_ConstrainedInteger():
	#	Min and max values the wrong way round...
	minValue = 2
	maxValue = 0
	testValue = 1
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedInteger(testValue, minimum=minValue, maximum=maxValue)

def test_minmax_ConstrainedInteger():
	#	Min and max values the right way round...
	minValue = 0
	maxValue = 2
	testValue = 1
	testConcrete = ConstrainedInteger(testValue, minimum=minValue, maximum=maxValue)
	assert isinstance(testConcrete, ConstrainedInteger)


##	ConstrainedString...

def test_Valid_ConstrainedString():
	#	Test a valid number...
	testValue = "test value"
	testConcrete = ConstrainedString(testValue)
	assert isinstance(testConcrete, ConstrainedString)

def test_Invalid_ConstrainedString():
	#	Test a valid number...
	testValue = 123
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedString(testValue)

def test_Valid_Size_ConstrainedString():
	#	Test a valid number...
	testValue = "test value"
	testSize = 12
	testConcrete = ConstrainedString(testValue)
	assert isinstance(testConcrete, ConstrainedString)

def test_Invalid_Size_ConstrainedString():
	#	Test a valid number...
	testValue = "test value"
	testSize = 3
	with pytest.raises(ConstrainedTypeException.InvalidConstraintAssignment):
		testConcrete = ConstrainedString(testValue, size=testSize)
	
