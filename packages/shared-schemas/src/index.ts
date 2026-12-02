import { z } from "zod";

export const scopeSchema = z.object({
  classLevel: z.number().int().min(6).max(10),
  subjectId: z.number().int().positive(),
  medium: z.enum(["bangla", "english"]),
  chapterId: z.number().int().positive().optional(),
  topic: z.string().optional(),
});

export const ragAskSchema = scopeSchema.extend({
  question: z.string().min(3),
});

export const typedEvaluationSchema = scopeSchema.extend({
  questionId: z.number().int().positive(),
  questionType: z.enum(["mcq", "short", "descriptive", "math_step"]),
  answer: z.string().min(1),
});
