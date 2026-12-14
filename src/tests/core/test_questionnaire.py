import pytest

from ...core.configuration import Configuration
from ...core.models import Questionnaire
from ...core.types import ConstrianedBoolean, ConstrainedDateTime, ConstrainedIdentifier, ConstrainedInteger, ConstrainedString, HospitalNumber

@pytest.fixture
def valid_Questionnaire() -> Questionnaire:
	return Questionnaire(
		questionnaireID = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER),
		association=ConstrainedString("American Knee Pain Questionnaire"),
		attribution=None,
		closed=None,
		description=ConstrainedString("This questionnaire assesses how your knee feels and functions during everyday activities such as walking, climbing stairs, and standing. Your answers help your clinical team measure pain levels, joint stability, and mobility over time so they can monitor your recovery and plan your care."),
		isDeleted=ConstrianedBoolean(False),
		opened=ConstrainedDateTime(""),
		title=None
	)