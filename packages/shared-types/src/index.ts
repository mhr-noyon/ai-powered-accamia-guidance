export type Medium = "bangla" | "english";

export type ScopeContext = {
  classLevel: 6 | 7 | 8 | 9 | 10;
  subjectId: number;
  medium: Medium;
  chapterId?: number;
  topic?: string;
};

export type RagAnswer = {
  answer: string;
  references: Array<{ source: string; page?: number }>;
  confidence: number;
};

export type EvaluationResult = {
  score: number;
  confidence: number;
  feedback: string;
};
