CREATE TABLE [QuestionnaireQuestion] (
	[QuestionID] INT PRIMARY KEY AUTOINCREMENT,
	[QuestionnaireID] INT NOT NULL,
	[QuestionOrder] INT NOT NULL ,
	[Question] TEXT NOT NULL,
	[QuestionTypeID] INT NOT NULL,
	[ScoringCategory] INT NOT NULL,
	[RandomiseAnswers] INT NOT NULL DEFAULT (0) CHECK ([RandomiseAnswers] = 0 OR [RandomiseAnswers] = 1),
	[IsRetired] INT NOT NULL DEFAULT (0) CHECK ([IsRetired] = 0 OR [IsRetired] = 1),
	FOREIGN KEY ([QuestionnaireID]) REFERENCES [Questionnaire]([QuestionnaireID]),
	FOREIGN KEY ([QuestionTypeID]) REFERENCES [LookupQuestionType]([LookupID])
);
CREATE INDEX [IX_QuestionnaireQuestion_QuestionOrder] ON [QuestionnaireQuestion] ([QuestionOrder]);
