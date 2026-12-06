/*
	SQLite Questionnaire schema creation.
		This script will create all of the necessary tables required for the application 
		and insert some temporary data for inspection.
	Author:
		P Weston
	Version Date:
		2026-10-21
	Version History:
	-------	-----------	---------------------------------------------------------- ----
	Version	Vers Date	Comments												  Init
	-------	-----------	---------------------------------------------------------- ----
	0.1		2026-10-21	Initial version.											PW
	-------	-----------	---------------------------------------------------------- ----
*/


--	Ensure that the FOREIGN KEYS pragma setting is enabled...
PRAGMA foreign_keys = ON;
--	Turn on the logging...
PRAGMA journal_mode = WAL;
--	Lock timeout control...
PRAGMA busy_timeout = 5000;
--	Set the lock synchronicity, based on safety levels...
PRAGMA synchronous = NORMAL;


/*
	Account
	The account table forms the simple basis for storing account level information, irrespective of the user demographics.
*/
CREATE TABLE [Account] (
	[AccountID] INTEGER PRIMARY KEY,
	[Username] TEXT NOT NULL CHECK (LENGTH([Username]) < 101),
	[PasswordHash] TEXT NOT NULL,
	[Role] TEXT NOT NULL CHECK ([Role] IN ('admin', 'doctor', 'patient')),
	[Opened] TEXT NOT NULL CHECK (Opened GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Opened]) IS NOT NULL),
	[Closed] TEXT CHECK (Closed IS NULL OR Closed GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Closed]) IS NOT NULL)
);
CREATE INDEX [IX_Account_Username] ON [Account] ([Username]);

/*
	Patient
	The patient table is a multi-functional table for the application. It provies, not only the patient demographics for the clinician, 
	but also the basic account details for the patient's access.
	Notes:
	 -	The hospital number is deliberately formatted to follow South Tees Hospitals' patient naming convention. This demonstrates the
	 	use of differing field checks against the data.
	 -	All dates in the database are stored as strings against the standard ISO-8601 date time format. This ensures easy conversion with
		any front-end framework.
	 -	This table ensures that at least one method of contact is stored for the patient and that a suitable address is entered (though
		this will not be PAF tested in the system).
*/
CREATE TABLE [Patient] (
	[PatientID] INTEGER PRIMARY KEY,
	[HospitalNumber] TEXT NOT NULL CHECK (HospitalNumber GLOB '[DJT][0-9][0-9][0-9][0-9][0-9][0-9]'),
	[Forename] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[Surname] TEXT NOT NULL CHECK (LENGTH([Surname]) < 101),
	[DateOfBirth] TEXT CHECK (DateOfBirth IS NULL OR DateOfBirth GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME(DateOfBirth) IS NOT NULL AND DATETIME(DateOfBirth) < DATETIME('now')),
	[AddressNumber] TEXT NOT NULL CHECK (LENGTH([AddressNumber]) BETWEEN 1 AND 100),
	[AddressStreet] TEXT CHECK (LENGTH([AddressStreet]) < 101),
	[AddressDistrict] TEXT CHECK (LENGTH([AddressDistrict]) < 101),
	[AddressTown] TEXT NOT NULL CHECK (LENGTH([AddressTown]) BETWEEN 1 AND 100),
	[AddressCounty] TEXT NOT NULL CHECK (LENGTH([AddressCounty]) BETWEEN 1 AND 100),
	[AddressPostcode] TEXT NOT NULL CHECK (LENGTH([AddressPostcode]) BETWEEN 6 AND 8),
	[Phone1] TEXT CHECK (LENGTH([Phone1]) BETWEEN 6 AND 20),
	[Phone2] TEXT CHECK (LENGTH([Phone2]) BETWEEN 6 AND 20),
	[Email]  TEXT CHECK ([Email] GLOB '?*@?*.?*'), 
	[AccountID] INTEGER NOT NULL UNIQUE, 
	CHECK ([Phone1] IS NOT NULL OR [Phone2] IS NOT NULL OR [Email] IS NOT NULL),
	FOREIGN KEY ([AccountID]) REFERENCES [Account]([AccountID])
);
--	Provides an index for speeding up searches on a patient hospital number...
CREATE INDEX [IX_Patient_HospitalNumber] ON [Patient] ([HospitalNumber]);
--	Provides an index for speeding up searches on a patient name...
CREATE INDEX [IX_Patient_SurnameForename] ON [Patient] ([Surname], [Forename]);

/*
	Questionnaire
	Allows the definition of a questionnaire - a collection of questions that can be asked of a patient (in our case). A questionnaire
	typically will have a definition of what the questionnaire aims to achieve, the association that that the questionnaire is related
	to (e.g. BPS - British Pain Society) and any attributions to author(s) and other organisations.
	Note:
	Questionnaires can be declared opened and closed. This allows the clinicians to see when the questionnaire was relevant until.
*/
CREATE TABLE [Questionnaire] (
	[QuestionnaireID] INTEGER PRIMARY KEY,
	[Title] TEXT CHECK (LENGTH([Title]) < 501),
	[Description] TEXT,
	[Association] TEXT,
	[Attribution] TEXT,
	[Opened] TEXT NOT NULL CHECK ([Opened] GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Opened]) IS NOT NULL),
	[Closed] TEXT CHECK ([Closed] IS NULL OR [Closed] GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Closed]) IS NOT NULL),
	[IsDeleted] INTEGER NOT NULL DEFAULT (0) CHECK ([IsDeleted] = 0 OR [IsDeleted] = 1)
);
--	Questionnaires can be sorted by their titles...
CREATE INDEX [IX_Questionnaire_Title] ON [Questionnaire] ([Title]);

/*
	LookupQuestionType
	A lookup table that defines allowable question types. This is primarily used when defining the questions in the first instance.
*/
CREATE TABLE [LookupQuestionType] (
	[LookupID] INTEGER PRIMARY KEY,
	[LookupValue] TEXT CHECK (LENGTH([LookupValue]) < 251),
	[IsDeleted] INTEGER NOT NULL DEFAULT (0) CHECK ([IsDeleted] = 0 OR [IsDeleted] = 1)
);

/*
	QuestionnaireQuestion
	Stores each question belonging to a questionnaire. The question type determines how the question will be displayed on the screen.
	Note:
	Only multi-answer type questions can technically have a score, presently. Qualitative answers would require grading, either by AI
	or by an examiner.
*/
CREATE TABLE [QuestionnaireQuestion] (
	[QuestionID] INTEGER PRIMARY KEY,
	[QuestionnaireID] INTEGER NOT NULL,
	[QuestionOrder] INTEGER NOT NULL ,
	[Question] TEXT NOT NULL,
	[QuestionTypeID] INTEGER NOT NULL,
	[ScoringCategory] INTEGER NOT NULL,
	[RandomiseAnswers] INTEGER NOT NULL DEFAULT (0) CHECK ([RandomiseAnswers] = 0 OR [RandomiseAnswers] = 1),
	[IsRetired] INTEGER NOT NULL DEFAULT (0) CHECK ([IsRetired] = 0 OR [IsRetired] = 1),
	FOREIGN KEY ([QuestionnaireID]) REFERENCES [Questionnaire]([QuestionnaireID]),
	FOREIGN KEY ([QuestionTypeID]) REFERENCES [LookupQuestionType]([LookupID])
);
--	This index will speed any sorting of questions within the output list...
CREATE INDEX [IX_QuestionnaireQuestion_QuestionOrder] ON [QuestionnaireQuestion] ([QuestionOrder]);

/*
	QuestionAnswer
	These are the potential multi-selection answers for the questions. Depending on the type of question, zero or more answers may be displayed.
	Note:
	If there are no answers for a question, this would typically be a text only response.
*/
CREATE TABLE [QuestionAnswer] (
	[AnswerID] INTEGER PRIMARY KEY,
	[QuestionID] INTEGER NOT NULL,
	[AnswerOrder] INTEGER NOT NULL CHECK ([AnswerOrder] < 251),
	[AnswerText] TEXT NOT NULL,
	[AnswerScore] INTEGER NOT NULL DEFAULT (0),
	[IsRetired] INTEGER NOT NULL DEFAULT (0) CHECK ([IsRetired] = 0 OR [IsRetired] = 1),
	FOREIGN KEY ([QuestionID]) REFERENCES [QuestionnaireQuestion]([QuestionID])
);
--	Index provides quick access for sorting...
CREATE INDEX [IX_QuestionAnswer_AnswerOrder] ON [QuestionAnswer] ([AnswerOrder]);

/*
	LookupSpecialty
	A simple lookup list for specialties.
*/
CREATE TABLE [LookupSpecialty] (
	[LookupID] INTEGER PRIMARY KEY,
	[LookupValue] TEXT CHECK (LENGTH([LookupValue]) < 250),
	[IsDeleted] INTEGER NOT NULL DEFAULT (0) CHECK ([IsDeleted] = 0 OR [IsDeleted] = 1)
);

/*
	Clinician
	This table stores details about the clinician and is an account details table, also.
*/
CREATE TABLE [Clinician] (
	[ClinicianID] INTEGER PRIMARY KEY,
	[Forename] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[Surname] TEXT NOT NULL CHECK (LENGTH([Surname]) < 101),
	[SpecialtyID] INTEGER NOT NULL,
	[AccountID] INTEGER NOT NULL UNIQUE,
	FOREIGN KEY ([SpecialtyID]) REFERENCES [LookupSpecialty]([LookupID]),
	FOREIGN KEY ([AccountID]) REFERENCES [Account]([AccountID])
);

/*
	PatientPainTest
	Generally, this table stores the details around the test the patient takes and who requested it.
*/
CREATE TABLE [PatientPainTest] (
	[PainTestID] INTEGER PRIMARY KEY,
	[QuestionnaireID] INTEGER NOT NULL,
	[PatientID] INTEGER NOT NULL,
	[WhenTestTaken] TEXT CHECK (WhenTestTaken IS NULL OR WhenTestTaken GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME(WhenTestTaken) IS NOT NULL),
	[RequestedByID] INTEGER NOT NULL,
	FOREIGN KEY ([PatientID]) REFERENCES [Patient]([PatientID]),
	FOREIGN KEY ([QuestionnaireID]) REFERENCES [Questionnaire]([QuestionnaireID]),
	FOREIGN KEY ([RequestedByID]) REFERENCES [Clinician]([ClinicianID])
);

/*
	PatientPainTestAnswer
	Stores the most basic response pattern based on the question being asked. Responses can be integer or string, presently; this may require change later, especially if other value types are required.
	Note:
	The choice of including both fields together was deliberate. SQLite mitigates against field bloat in the way it stores its data. Therefore, if a numeric value is selected, then the string response
	can be zero-bytes in length. However, this could be both, especially if an 'Other' is specified as a list element. Such options can be determined by the question's base type.
*/
CREATE TABLE [PatientPainTestAnswer] (
	[PainTestID] INTEGER NOT NULL,
	[AnswerID] INTEGER NOT NULL,
	[SelectedValue] INT,
	[ResponseText] TEXT CHECK (LENGTH([ResponseText]) < 4001),
	FOREIGN KEY ([PainTestID]) REFERENCES [PatientPainTest]([PainTestID]),
	FOREIGN KEY ([AnswerID]) REFERENCES [QuestionAnswer]([AnswerID]), 
	PRIMARY KEY ([PainTestID], [AnswerID])
);

/*
	Administrator
	Provides storage for the absolute minimal account detail requirements - Forename and Surname.
*/
CREATE TABLE [Administrator] (
	[AdministratorID] INTEGER PRIMARY KEY,
	[Forename] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[Surname] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[AccountID] INTEGER NOT NULL UNIQUE
);

--	Views	-----------------------------------------------------------------------------------------------------------------------

/*
	GetAllAccounts
	Returns a list of all accounts, irrespective of state (open/closed). This also includes the linked forename and surname of the
	user and their respective role.
*/
CREATE VIEW GetAllAccounts AS
	SELECT 
		A.AccountID,
		Username,
		Forename,
		Surname,
		PasswordHash,
		Role,
		Opened, 
		Closed 
	FROM 
		Account A
		INNER JOIN
		(SELECT 
			AccountID,
			Forename,
			Surname 
		FROM
			Patient
			
		UNION ALL 
		
		SELECT 
			AccountID, 
			Forename,
			Surname
		FROM 
			Clinician
		
		UNION ALL 
		
		SELECT 
			AccountID,
			Forename,
			Surname
		FROM 
			Administrator) D
			ON	A.AccountID = D.AccountID 
