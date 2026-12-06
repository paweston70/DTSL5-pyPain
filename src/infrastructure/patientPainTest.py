CREATE TABLE [PatientPainTest] (
	[PainTestID] INT PRIMARY KEY AUTOINCREMENT,
	[QuestionnaireID] INT NOT NULL,
	[PatientID] INT NOT NULL,
	[WhenTestTaken] TEXT CHECK (WhenTestTaken IS NULL OR WhenTestTaken GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME(WhenTestTaken) IS NOT NULL),
	[RequestedByID] INT NOT NULL,
	FOREIGN KEY ([PatientID]) REFERENCES [Patient]([PatientID]),
	FOREIGN KEY ([QuestionnaireID]) REFERENCES [Questionnaire]([QuestionnaireID]),
	FOREIGN KEY ([RequestedByID]) REFERENCES [Consultant]([ConsultantID])
);
