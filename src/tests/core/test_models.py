import pytest
from datetime import datetime


from core.configuration import Configuration
from core.models import Account, Administrator, Clinician, QuestionType, ScoringCategory, Specialty, Patient, PatientPainTest, PatientPainTestAnswer, QuestionAnswer, Questionnaire, QuestionnaireQuestion, Questionnaire
from core.types import ConstrainedBoolean, ConstrainedDateTime, ConstrainedHospitalNumber , ConstrainedIdentifier, ConstrainedInteger, ConstrainedString


##	Globals for shared lookup...
#	NOTE: (To self) - don't forget to uyse 'global test<Whatever>' at the start of each definition test.
testAccount = None
testClinician = None
testScoringCategory = None
testSpecialty = None
testPatient = None
testPatientPainTest = None
testQuestionAnswer = None
testQuestionnaire = None
testQuestionnaireQuestion = None
testQuestionType = None


##	Lookup definitions...
#	I've defined the lookup definitions here so they are available for later models.
#	NOTE: In theory, all lookups should be the same, as they are all based on the Lookup Hasable base class.


##	Lookup: QuestionType

def test_Valid_QuestionType():
	global testQuestionType
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_LookupValue = ConstrainedString("pweston")
	t_IsDeleted = ConstrainedBoolean(False)
	#	NOTE: Switched to the global QuestionType here, to provide a valid value for other elements.
	testQuestionType = QuestionType(
		t_Identifier, 
		t_LookupValue, 
		t_IsDeleted 
	)
	assert (t_Identifier == testQuestionType.Identifier and 
			t_LookupValue == testQuestionType.LookupValue and 
			t_IsDeleted == testQuestionType.IsDeleted
	)

def test_Valid_new_QuestionType():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_LookupValue = ConstrainedString("pweston")
	t_IsDeleted = ConstrainedBoolean(False)
	testValue = QuestionType(
		t_Identifier, 
		t_LookupValue, 
		t_IsDeleted 
	)
	assert (t_Identifier == testValue.Identifier and 
			t_LookupValue == testValue.LookupValue and 
			t_IsDeleted == testValue.IsDeleted
	)


##	Lookup: ScoringCategory

def test_Valid_ScoringCategory():
	global testScoringCategory
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_LookupValue = ConstrainedString("pweston")
	t_IsDeleted = ConstrainedBoolean(False)
	#	NOTE: Switched to the global QuestionType here, to provide a valid value for other elements.
	testScoringCategory = ScoringCategory(
		t_Identifier, 
		t_LookupValue, 
		t_IsDeleted 
	)
	assert (t_Identifier == testScoringCategory.Identifier and 
			t_LookupValue == testScoringCategory.LookupValue and 
			t_IsDeleted == testScoringCategory.IsDeleted
	)

def test_Valid_new_ScoringCategory():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_LookupValue = ConstrainedString("pweston")
	t_IsDeleted = ConstrainedBoolean(False)
	testValue = ScoringCategory(
		t_Identifier, 
		t_LookupValue, 
		t_IsDeleted 
	)
	assert (t_Identifier == testValue.Identifier and 
			t_LookupValue == testValue.LookupValue and 
			t_IsDeleted == testValue.IsDeleted
	)


##	Lookup: Specialty

def test_Valid_new_Specialty():
	global testSpecialty
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_LookupValue = ConstrainedString("pweston")
	t_IsDeleted = ConstrainedBoolean(False)
	#	NOTE: Switched to the global Specialty here, to provide a valid value for other elements.
	testSpecialty = Specialty(
		t_Identifier, 
		t_LookupValue, 
		t_IsDeleted 
	)
	assert (t_Identifier == testSpecialty.Identifier and 
			t_LookupValue == testSpecialty.LookupValue and 
			t_IsDeleted == testSpecialty.IsDeleted
	)

def test_Valid_Specialty():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_LookupValue = ConstrainedString("pweston")
	t_IsDeleted = ConstrainedBoolean(False)
	testValue = Specialty(
		t_Identifier, 
		t_LookupValue, 
		t_IsDeleted 
	)
	assert (t_Identifier == testValue.Identifier and 
			t_LookupValue == testValue.LookupValue and 
			t_IsDeleted == testValue.IsDeleted
	)


##	Standard models - dependency order...


##	Questionnaire...

def test_Valid_Questionnaire():
	global testQuestionnaire
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_Association = ConstrainedString("American Othopaedic Association")
	t_Attribution = ConstrainedString("Uncredited")
	t_Closed = ConstrainedDateTime(None)
	t_Description = ConstrainedString("This questionnaire assesses how your knee feels and functions during everyday activities such as walking, climbing stairs, and standing. Your answers help your clinical team measure pain levels, joint stability, and mobility over time so they can monitor your recovery and plan your care.")
	t_IsDeleted = ConstrainedBoolean(None)
	t_Opened = ConstrainedDateTime("2026-12-16T00:00:00Z")
	t_Title = ConstrainedString("American Knee Pain Questionnaire")
	testQuestionnaire = Questionnaire(
		identifier=t_Identifier, 
		association=t_Association,
		attribution=t_Attribution,
		closed=t_Closed,
		description=t_Description,
		isDeleted=t_IsDeleted,
		opened=t_Opened,
		title=t_Title, 
	)
	assert (testQuestionnaire.Association == t_Association and 
			testQuestionnaire.Attribution == t_Attribution and 
			testQuestionnaire.Closed == t_Closed and 
			testQuestionnaire.Description == t_Description and 
			testQuestionnaire.Identifier == t_Identifier and 
			testQuestionnaire.IsDeleted == t_IsDeleted and 
			testQuestionnaire.Opened == t_Opened and 
			testQuestionnaire.Title == t_Title )

def test_Valid_new_Questionnaire():
	#	New model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Association = ConstrainedString("American Othopaedic Association")
	t_Attribution = ConstrainedString("Uncredited")
	t_Closed = ConstrainedDateTime(None)
	t_Description = ConstrainedString("This questionnaire assesses how your knee feels and functions during everyday activities such as walking, climbing stairs, and standing. Your answers help your clinical team measure pain levels, joint stability, and mobility over time so they can monitor your recovery and plan your care.")
	t_IsDeleted = ConstrainedBoolean(None)
	t_Opened = ConstrainedDateTime("2026-12-16T00:00:00Z")
	t_Title = ConstrainedString("American Knee Pain Questionnaire")
	testValue = Questionnaire(
		identifier=t_Identifier, 
		association=t_Association,
		attribution=t_Attribution,
		closed=t_Closed,
		description=t_Description,
		isDeleted=t_IsDeleted,
		opened=t_Opened,
		title=t_Title, 
	)
	assert (testValue.Association == t_Association and 
			testValue.Attribution == t_Attribution and 
			testValue.Closed == t_Closed and 
			testValue.Description == t_Description and 
			testValue.Identifier == t_Identifier and 
			testValue.IsDeleted == t_IsDeleted and 
			testValue.Opened == t_Opened and 
			testValue.Title == t_Title and 
			testValue.IsNewRecord
	)


##	QuestionnaireQuestion...

def test_valid_QuestionnaireQuestion():
	global testQuestionnaireQuestion
	#	New model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_Questionnaire = testQuestionnaire
	t_QuestionOrder = ConstrainedInteger(1)
	t_Question = ConstrainedString("What is 1 + 1?")
	t_QuestionType = testQuestionType
	t_ScoringCategory = testScoringCategory
	t_RandomiseAnswers = ConstrainedBoolean(True)
	t_IsRetired = ConstrainedBoolean(False)
	testQuestionnaireQuestion = QuestionnaireQuestion(
		identifier = t_Identifier, 
		questionnaire = t_Questionnaire, 
		questionOrder = t_QuestionOrder, 
		question = t_Question, 
		questionType = t_QuestionType, 
		scoringCategory = t_ScoringCategory, 
		randomiseAnswers = t_RandomiseAnswers, 
		isRetired = t_IsRetired, 
	)
	assert (t_Identifier == testQuestionnaireQuestion.Identifier and
			t_Questionnaire == testQuestionnaireQuestion.Questionnaire and
			t_QuestionOrder == testQuestionnaireQuestion.QuestionOrder and
			t_Question == testQuestionnaireQuestion.Question and
			t_QuestionType == testQuestionnaireQuestion.QuestionType and
			t_ScoringCategory == testQuestionnaireQuestion.ScoringCategory and
			t_RandomiseAnswers == testQuestionnaireQuestion.RandomiseAnswers and
			t_IsRetired == testQuestionnaireQuestion.IsRetired 
	)

def test_Valid_new_QuestionnaireQuestion():
	#	New model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Questionnaire = testQuestionnaire
	t_QuestionOrder = ConstrainedInteger(1)
	t_Question = ConstrainedString("What is 1 + 1?")
	t_QuestionType = testQuestionType
	t_ScoringCategory = testScoringCategory
	t_RandomiseAnswers = ConstrainedBoolean(True)
	t_IsRetired = ConstrainedBoolean(False)
	testValue = QuestionnaireQuestion(
		identifier = t_Identifier, 
		questionnaire = t_Questionnaire, 
		questionOrder = t_QuestionOrder, 
		question = t_Question, 
		questionType = t_QuestionType, 
		scoringCategory = t_ScoringCategory, 
		randomiseAnswers = t_RandomiseAnswers, 
		isRetired = t_IsRetired, 
	)
	assert (t_Identifier == testValue.Identifier and
			t_Questionnaire == testValue.Questionnaire and
			t_QuestionOrder == testValue.QuestionOrder and
			t_Question == testValue.Question and
			t_QuestionType == testValue.QuestionType and
			t_ScoringCategory == testValue.ScoringCategory and
			t_RandomiseAnswers == testValue.RandomiseAnswers and
			t_IsRetired == testValue.IsRetired 
	)


##	Account...

def test_Valid_Account():
	global testAccount
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_UserName = ConstrainedString("pweston")
	t_PasswordHash = ConstrainedString("e7b49f2c8a10d3e5b6f9a2c4d8e1f0b3a7c5e9d2f4a8b1c6e3d0f7a9b2c5e8d1")
	t_Opened = ConstrainedDateTime(datetime.now())
	t_Closed = ConstrainedDateTime(None)
	#	NOTE: Switched to the global account here, to provide a valid value for other elements.
	testAccount = Account(
		t_Identifier,
		t_UserName,
		t_PasswordHash,
		t_Opened,
		t_Closed
	)
	assert (t_Identifier == testAccount.Identifier and 
			t_UserName == testAccount.UserName and 
			t_PasswordHash == testAccount.PasswordHash and 
			t_Opened == testAccount.Opened and 
			t_Closed == testAccount.Closed
	) 

def test_Valid_new_Account():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_UserName = ConstrainedString("pweston")
	t_PasswordHash = ConstrainedString("e7b49f2c8a10d3e5b6f9a2c4d8e1f0b3a7c5e9d2f4a8b1c6e3d0f7a9b2c5e8d1")
	t_Opened = ConstrainedDateTime(datetime.now())
	t_Closed = ConstrainedDateTime(None)
	testValue = Account(
		t_Identifier,
		t_UserName,
		t_PasswordHash,
		t_Opened,
		t_Closed
	)
	assert (t_Identifier == testValue.Identifier and 
			t_UserName == testValue.UserName and 
			t_PasswordHash == testValue.PasswordHash and 
			t_Opened == testValue.Opened and 
			t_Closed == testValue.Closed and 
			testValue.IsNewRecord
	)


##	Administrator...

def test_Valid_Administrator():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_Forename = ConstrainedString("Paul")
	t_Surname = ConstrainedString("Weston")
	t_Account = testAccount
	testValue = Administrator(
		t_Identifier,
		t_Forename,
		t_Surname,
		t_Account,
	)
	assert (t_Identifier == testValue.Identifier and 
			t_Forename == testValue.Forename and 
			t_Surname == testValue.Surname
	)

def test_Valid_new_Administrator():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Forename = ConstrainedString("Paul")
	t_Surname = ConstrainedString("Weston")
	t_Account = testAccount
	testValue = Administrator(
		t_Identifier,
		t_Forename,
		t_Surname,
		t_Account,
	)
	assert (t_Identifier == testValue.Identifier and 
			t_Forename == testValue.Forename and 
			t_Surname == testValue.Surname and 
			testValue.IsNewRecord
	) 


##	Clinician...

def test_Valid_Clinician():
	#	Globals...
	global testClinician
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_Forename = ConstrainedString("Paul")
	t_Surname = ConstrainedString("Weston")
	t_Specialty = testSpecialty
	t_Account = testAccount
	testClinician = Clinician(
		identifier = t_Identifier,
		forename = t_Forename,
		surname = t_Surname,
		specialty = t_Specialty, 
		account = t_Account,
	)
	assert (t_Identifier == testClinician.Identifier and 
			t_Forename == testClinician.Forename and 
			t_Surname == testClinician.Surname and 
			t_Specialty == testClinician.Specialty and
			t_Account == testClinician.Account
	)

def test_Valid_new_Clinician():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Forename = ConstrainedString("Paul")
	t_Surname = ConstrainedString("Weston")
	t_Specialty = testSpecialty
	t_Account = testAccount
	testValue = Clinician(
		identifier = t_Identifier,
		forename = t_Forename,
		surname = t_Surname,
		specialty = t_Specialty, 
		account = t_Account,
	)
	assert (t_Identifier == testValue.Identifier and 
			t_Forename == testValue.Forename and 
			t_Surname == testValue.Surname and 
			t_Specialty == testValue.Specialty and
			t_Account == testValue.Account
	)


##	Patient...

def test_Valid_Patient():
	global testPatient
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_HospitalNumber = ConstrainedHospitalNumber("J123456")
	t_Forename = ConstrainedString("John")
	t_Surname = ConstrainedString("Smith")
	t_DateOfBirth = ConstrainedDateTime(datetime(1970,1,1))
	t_AddressNumber = ConstrainedString("10")
	t_AddressStreet = ConstrainedString("The Street")
	t_AddressDistrict = ConstrainedString("The District")
	t_AddressTown = ConstrainedString("The Town")
	t_AddressCounty = ConstrainedString("Countyshire")
	t_AddressPostcode = ConstrainedString("TT0 0TT")
	t_Phone1 = ConstrainedString("07777777777")
	t_Phone2 = ConstrainedString("01234567890")
	t_Email = ConstrainedString("spam@spam.com")
	testPatient = Patient(
		identifier = t_Identifier,
		hospitalNumber = t_HospitalNumber,
		forename = t_Forename,
		surname = t_Surname,
		dateOfBirth = t_DateOfBirth,
		addressNumber = t_AddressNumber,
		addressStreet = t_AddressStreet,
		addressDistrict = t_AddressDistrict,
		addressTown = t_AddressTown,
		addressCounty = t_AddressCounty,
		addressPostcode = t_AddressPostcode,
		phone1 = t_Phone1,
		phone2 = t_Phone2,
		email = t_Email,
	)
	assert (t_Identifier == testPatient.Identifier and
			t_HospitalNumber == testPatient.HospitalNumber and
			t_Forename == testPatient.Forename and
			t_Surname == testPatient.Surname and
			t_DateOfBirth == testPatient.DateOfBirth and
			t_AddressNumber == testPatient.AddressNumber and
			t_AddressStreet == testPatient.AddressStreet and
			t_AddressDistrict == testPatient.AddressDistrict and
			t_AddressTown == testPatient.AddressTown and
			t_AddressCounty == testPatient.AddressCounty and
			t_AddressPostcode == testPatient.AddressPostcode and
			t_Phone1 == testPatient.Phone1 and
			t_Phone2 == testPatient.Phone2 and
			t_Email == testPatient.Email 
	)

def test_Valid_new_Patient():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_HospitalNumber = ConstrainedHospitalNumber("J123456")
	t_Forename = ConstrainedString("John")
	t_Surname = ConstrainedString("Smith")
	t_DateOfBirth = ConstrainedDateTime(datetime(1970,1,1))
	t_AddressNumber = ConstrainedString("10")
	t_AddressStreet = ConstrainedString("The Street")
	t_AddressDistrict = ConstrainedString("The District")
	t_AddressTown = ConstrainedString("The Town")
	t_AddressCounty = ConstrainedString("Countyshire")
	t_AddressPostcode = ConstrainedString("TT0 0TT")
	t_Phone1 = ConstrainedString("07777777777")
	t_Phone2 = ConstrainedString("01234567890")
	t_Email = ConstrainedString("spam@spam.com")
	testValue = Patient(
		identifier = t_Identifier,
		hospitalNumber = t_HospitalNumber,
		forename = t_Forename,
		surname = t_Surname,
		dateOfBirth = t_DateOfBirth,
		addressNumber = t_AddressNumber,
		addressStreet = t_AddressStreet,
		addressDistrict = t_AddressDistrict,
		addressTown = t_AddressTown,
		addressCounty = t_AddressCounty,
		addressPostcode = t_AddressPostcode,
		phone1 = t_Phone1,
		phone2 = t_Phone2,
		email = t_Email,
	)
	assert (t_Identifier == testValue.Identifier and
			t_HospitalNumber == testValue.HospitalNumber and
			t_Forename == testValue.Forename and
			t_Surname == testValue.Surname and
			t_DateOfBirth == testValue.DateOfBirth and
			t_AddressNumber == testValue.AddressNumber and
			t_AddressStreet == testValue.AddressStreet and
			t_AddressDistrict == testValue.AddressDistrict and
			t_AddressTown == testValue.AddressTown and
			t_AddressCounty == testValue.AddressCounty and
			t_AddressPostcode == testValue.AddressPostcode and
			t_Phone1 == testValue.Phone1 and
			t_Phone2 == testValue.Phone2 and
			t_Email == testValue.Email 
	)


##	PatientPainTest...

def test_Valid_PatientPainTest():
	global testPatientPainTest
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_Patient = testPatient
	t_Questionnaire = testQuestionnaire
	t_WhenTestTaken = ConstrainedDateTime(datetime(2026,12,1))
	t_RequestedBy = testClinician
	testPatientPainTest = PatientPainTest(
		identifier = t_Identifier,
		patient = t_Patient,
		questionnaire = t_Questionnaire,
		whenTestTaken = t_WhenTestTaken,
		requestedBy = t_RequestedBy,
	)
	assert (t_Identifier == testPatientPainTest.Identifier and 
			t_Patient == testPatientPainTest.Patient and 
			t_Questionnaire == testPatientPainTest.Questionnaire and 
			t_WhenTestTaken == testPatientPainTest.WhenTestTaken and 
			t_RequestedBy == testPatientPainTest.RequestedBy 
	)

def test_Valid_new_PatientPainTest():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Patient = testPatient
	t_Questionnaire = testQuestionnaire
	t_WhenTestTaken = ConstrainedDateTime(datetime(2026,12,1))
	t_RequestedBy = testClinician
	testValue = PatientPainTest(
		identifier = t_Identifier,
		patient = t_Patient,
		questionnaire = t_Questionnaire,
		whenTestTaken = t_WhenTestTaken,
		requestedBy = t_RequestedBy,
	)
	assert (t_Identifier == testValue.Identifier and 
			t_Patient == testValue.Patient and 
			t_Questionnaire == testValue.Questionnaire and 
			t_WhenTestTaken == testValue.WhenTestTaken and 
			t_RequestedBy == testValue.RequestedBy 
	)


##	QuestionAnswer...

def test_Valid_QuestionAnswer():
	global testQuestionAnswer
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(1)
	t_Question = testQuestionnaireQuestion
	t_AnswerOrder = ConstrainedInteger(1)
	t_AnswerText = ConstrainedString("Answer a question...")
	t_AnswerScore = ConstrainedInteger(5)
	t_IsRetired = ConstrainedBoolean(False)
	testQuestionAnswer = PatientPainTest(
		identifier = t_Identifier,
		question = t_Question,
		answerOrder = t_AnswerOrder,
		answerText = t_AnswerText,
		answerScore = t_AnswerScore,
		isRetired = t_IsRetired,
	)
	assert (t_Identifier == testQuestionAnswer.Identifier and
			t_Question == testQuestionAnswer.Question and
			t_AnswerOrder == testQuestionAnswer.AnswerOrder and
			t_AnswerText == testQuestionAnswer.AnswerText and
			t_AnswerScore == testQuestionAnswer.AnswerScore and
			t_IsRetired == testQuestionAnswer.IsRetired
	)

def test_Valid_QuestionAnswer():
	global testQuestionAnswer
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Question = testQuestionnaireQuestion
	t_AnswerOrder = ConstrainedInteger(1)
	t_AnswerText = ConstrainedString("Answer a question...")
	t_AnswerScore = ConstrainedInteger(5)
	t_IsRetired = ConstrainedBoolean(False)
	testQuestionAnswer = QuestionAnswer(
		identifier = t_Identifier,
		question = t_Question,
		answerOrder = t_AnswerOrder,
		answerText = t_AnswerText,
		answerScore = t_AnswerScore,
		isRetired = t_IsRetired,
	)
	assert (t_Identifier == testQuestionAnswer.Identifier and
			t_Question == testQuestionAnswer.Question and
			t_AnswerOrder == testQuestionAnswer.AnswerOrder and
			t_AnswerText == testQuestionAnswer.AnswerText and
			t_AnswerScore == testQuestionAnswer.AnswerScore and
			t_IsRetired == testQuestionAnswer.IsRetired
	)

def test_Valid_new_QuestionAnswer():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_Question = testQuestionnaireQuestion
	t_AnswerOrder = ConstrainedInteger(1)
	t_AnswerText = ConstrainedString("Answer a question...")
	t_AnswerScore = ConstrainedInteger(5)
	t_IsRetired = ConstrainedBoolean(False)
	testValue = QuestionAnswer(
		identifier = t_Identifier,
		question = t_Question,
		answerOrder = t_AnswerOrder,
		answerText = t_AnswerText,
		answerScore = t_AnswerScore,
		isRetired = t_IsRetired,
	)
	assert (t_Identifier == testValue.Identifier and 
			t_Identifier == testValue.Identifier and
			t_Question == testValue.Question and
			t_AnswerOrder == testValue.AnswerOrder and
			t_AnswerText == testValue.AnswerText and
			t_AnswerScore == testValue.AnswerScore and
			t_IsRetired == testValue.IsRetired 
	)


##	PatientPainTestAnswer...
#	NOTE: There is no need for a 'new' test as, theoretically, all responses to questions are going to be new. Only the creation process needs testing.

def test_Valid_new_PatientPainTestAnswer():
	#	Model creation...
	t_Identifier = ConstrainedIdentifier(Configuration.NEW_RECORD_IDENTIFIER)
	t_PainTest = testPatientPainTest
	t_Answer = testQuestionAnswer
	t_SelectedValue = ConstrainedInteger(1)
	t_ResponseText = ConstrainedString("Arbitrary answer.")
	testValue = PatientPainTestAnswer(
		identifier = t_Identifier,
		painTest = t_PainTest,
		answer = t_Answer,
		selectedValue = t_SelectedValue,
		responseText = t_ResponseText,
	)
	assert (t_Identifier == testValue.Identifier and 
			t_PainTest == testValue.PainTest and 
			t_Answer == testValue.Answer and 
			t_SelectedValue == testValue.SelectedValue and 
			t_ResponseText == testValue.ResponseText 
	)
