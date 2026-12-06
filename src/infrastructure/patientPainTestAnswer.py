CREATE TABLE [PatientPainTestAnswer] (
	[PainTestID] INT PRIMARY KEY,
	[AnswerID] INT NOT NULL,
	[SelectedValue] INT,
	[ResponseText] TEXT CHECK (LENGTH([ResponseText]) < 4001),
	FOREIGN KEY ([PainTestID]) REFERENCES [PatientPainTest]([PainTestID]),
	FOREIGN KEY ([AnswerID]) REFERENCES [QuestionAnswer]([AnswerID]), 
	PRIMARY KEY ([PatientTestID], [AnswerID])
);
