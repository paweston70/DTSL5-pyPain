CREATE TABLE [Questionnaire] (
	[QuestionnaireID] INT PRIMARY KEY AUTOINCREMENT,
	[Title] TEXT CHECK (LENGTH([Title]) < 501),
	[Description] TEXT,
	[Association] TEXT,
	[Attribution] TEXT,
	[Opened] TEXT NOT NULL CHECK ([Opened] GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Opened]) IS NOT NULL),
	[Closed] TEXT CHECK ([Closed] IS NULL OR [Closed] GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Closed]) IS NOT NULL),
	[IsDeleted] INT NOT NULL DEFAULT (0) CHECK ([IsDeleted] = 0 OR [IsDeleted] = 1)
);
