CREATE TABLE [Account] (
	[AccountID] INT PRIMARY KEY AUTOINCREMENT,
	[Username] TEXT NOT NULL CHECK (LENGTH([Username]) < 101),
	[PasswordHash] TEXT NOT NULL,
	[Role] TEXT NOT NULL CHECK ([Role] IN ('admin', 'doctor', 'patient')),
	[Opened] TEXT NOT NULL CHECK (Opened GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Opened]) IS NOT NULL),
	[Closed] TEXT CHECK (Closed IS NULL OR Closed GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME([Closed]) IS NOT NULL)
);
CREATE INDEX [IX_Account_Username] ON [Account] ([Username]);
