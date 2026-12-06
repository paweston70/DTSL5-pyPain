CREATE TABLE [Patient] (
	[PatientID] INT PRIMARY KEY AUTOINCREMENT,
	[HospitalNumber] TEXT NOT NULL CHECK (HospitalNumber GLOB '[DJT][0-9][0-9][0-9][0-9][0-9][0-9]'),
	[Forename] TEXT NOT NULL CHECK (LENGTH([Forename]) < 101),
	[Surname] TEXT NOT NULL CHECK (LENGTH([Surname]) < 101),
	[DateOfBirth] TEXT CHECK (DateOfBirth IS NULL OR DateOfBirth GLOB '[2][0][0-9][0-9]-[0-1][0-9]-[0-3][0-9]T[0-2][0-9]:[0-5][0-9]:[0-5][0-9].[0-9][0-9][0-9]Z' AND DATETIME(DateOfBirth) IS NOT NULL),
	[AddressNumber] TEXT NOT NULL CHECK (LENGTH([AddressNumber]) BETWEEN 1 AND 100),
	[AddressStreet] TEXT CHECK (LENGTH([AddressStreet]) < 101),
	[AddressDistrict] TEXT CHECK (LENGTH([AddressDistrict]) < 101),
	[AddressTown] TEXT NOT NULL CHECK (LENGTH([AddressTown]) BETWEEN 1 AND 100),
	[AddressCounty] TEXT NOT NULL CHECK (LENGTH([AddressCounty]) BETWEEN 1 AND 100),
	[AddressPostcode] TEXT NOT NULL CHECK (LENGTH([AddressPostcode]) BETWEEN 6 AND 8),
	[Phone1] TEXT CHECK (LENGTH([Phone1]) BETWEEN 6 AND 20),
	[Phone2] TEXT CHECK (LENGTH([Phone2]) BETWEEN 6 AND 20),
	[Email]  TEXT CHECK ([Email] GLOB '?*@?*.?*'), 
	CHECK ([Phone1] IS NOT NULL OR [Phone2] IS NOT NULL OR [Email] IS NOT NULL),
	[AccountID] INT NOT NULL UNIQUE, 
	FOREIGN KEY ([AccountID]) REFERENCES [Account]([AccountID])
);
CREATE INDEX [IX_Patient_HospitalNumber] ON [Patient] ([HospitalNumber]);
CREATE INDEX [IX_Patient_Surname] ON [Patient] ([Surname]);
