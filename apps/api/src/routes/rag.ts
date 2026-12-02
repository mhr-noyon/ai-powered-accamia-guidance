import { Router } from "express";
import { z } from "zod";
import { callAI } from "../services/aiClient";

const ragAskSchema = z.object({
  classLevel: z.number().min(6).max(10),
  subjectId: z.number().int().positive(),
  medium: z.enum(["bangla", "english"]),
  chapterId: z.number().int().positive().optional(),
  topic: z.string().optional(),
  question: z.string().min(3),
  contextChunks: z.array(z.record(z.string(), z.any())).optional(),
});

export const ragRouter = Router();

ragRouter.post("/rag/ask", async (req, res) => {
  const parsed = ragAskSchema.safeParse(req.body);
  if (!parsed.success) {
    return res.status(400).json({ error: parsed.error.flatten() });
  }

  const payload = parsed.data;
  const aiResponse = await callAI<{
    answer: string;
    references: Array<{ source: string; page?: number }>;
    confidence: number;
  }>("/rag/answer", payload);

  res.json(aiResponse);
});
