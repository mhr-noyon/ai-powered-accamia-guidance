import { Router } from "express";
import { z } from "zod";
import { callAI } from "../services/aiClient";

const generateTestSchema = z.object({
  classLevel: z.number().min(6).max(10),
  subjectId: z.number().int().positive(),
  medium: z.enum(["bangla", "english"]),
  chapterId: z.number().int().positive(),
  topic: z.string().optional(),
  difficulty: z.enum(["easy", "medium", "hard"]),
  questionCount: z.number().int().min(1).max(50),
  questionTypes: z.array(z.enum(["mcq", "short", "descriptive"])).min(1),
});

export const testsRouter = Router();

testsRouter.post("/tests/generate", async (req, res) => {
  const parsed = generateTestSchema.safeParse(req.body);
  if (!parsed.success) {
    return res.status(400).json({ error: parsed.error.flatten() });
  }

  const generated = await callAI<{ testId: string; status: string }>(
    "/tests/generate",
    parsed.data,
  );

  res.json(generated);
});
