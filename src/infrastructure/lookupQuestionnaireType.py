CREATE TABLE [LookupQuestionType] (
	[LookupID] INT PRIMARY KEY AUTOINCREMENT,
	[LookupValue] TEXT CHECK (LENGTH([LookupValue]) < 251),
	[IsDeleted] INT NOT NULL DEFAULT (0) CHECK ([IsDeleted] = 0 OR [IsDeleted] = 1)
);
