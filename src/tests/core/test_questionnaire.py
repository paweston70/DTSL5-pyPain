import pytest

from core.configuration import Configuration
from core.models import Questionnaire
from core.types import ConstrainedBoolean, ConstrainedDateTime, ConstrainedHospitalNumber , ConstrainedIdentifier, ConstrainedInteger, ConstrainedString


##	Account...

def test_valid_Questionnaire():
	#	Model creation...
	t_Association = ConstrainedString("American Othopaedic Association")
	t_Attribution = ConstrainedString("Uncredited")
	t_Closed = None
	t_Description = ConstrainedString("This questionnaire assesses how your knee feels and functions during everyday activities such as walking, climbing stairs, and standing. Your answers help your clinical team measure pain levels, joint stability, and mobility over time so they can monitor your recovery and plan your care.")
	t_Identifier = ConstrainedInteger(1)
	t_IsDeleted = None
	t_Opened = ConstrainedDateTime("2026-12-16T00:00:00Z")
	t_Title = ConstrainedString("American Knee Pain Questionnaire")
	testValue = Questionnaire(
		association=t_Association,
		attribution=t_Attribution,
		closed=t_Closed,
		description=t_Description,
		questionnaireID=t_Identifier,
		isDeleted=t_IsDeleted,
		opened=t_Opened,
		title=t_Title
	)
	assert (testValue.Association == t_Association and 
			testValue.Attribution == t_Attribution and 
			testValue.Closed == t_Closed and 
			testValue.Description == t_Description and 
			testValue.Identifier == t_Identifier and 
			testValue.IsDeleted == t_IsDeleted and 
			testValue.Opened == t_Opened and 
			testValue.Title == t_Title )
