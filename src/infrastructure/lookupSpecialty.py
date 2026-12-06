CREATE TABLE [LookupSpecialty] (
	[LookupID] INT PRIMARY KEY AUTOINCREMENT,
	[LookupValue] TEXT CHECK (LENGTH([LookupValue]) < 250),
	[IsDeleted] INT NOT NULL DEFAULT (0) CHECK ([IsDeleted] = 0 OR [IsDeleted] = 1)
);
