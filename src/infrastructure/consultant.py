CREATE TABLE [Consultant] (
	[ConsultantID] INT PRIMARY KEY AUTOINCREMENT,
	[Forename] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[Surname] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[SpecialtyID] INT NOT NULL,
	[AccountID] INT NOT NULL UNIQUE,
	FOREIGN KEY ([SpecialtyID]) REFERENCES [LookupSpecialty]([LookupID]),
	FOREIGN KEY ([AccountID]) REFERENCES [Account]([AccountID])
);
