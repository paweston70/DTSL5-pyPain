CREATE TABLE [QuestionAnswer] (
	[AnswerID] INT PRIMARY KEY AUTOINCREMENT,
	[QuestionID] INT NOT NULL,
	[AnswerOrder] INT NOT NULL CHECK ([AnswerOrder] < 251),
	[AnswerText] TEXT NOT NULL,
	[AnswerScore] INT NOT NULL DEFAULT (0),
	[IsRetired] INT NOT NULL DEFAULT (0) CHECK ([IsRetired] = 0 OR [IsRetired] = 1),
	FOREIGN KEY ([QuestionID]) REFERENCES [QuestionnaireQuestion]([QuestionID])
);
CREATE INDEX [IX_QuestionAnswer_AnswerOrder] ON [QuestionAnswer] ([AnswerOrder]);
