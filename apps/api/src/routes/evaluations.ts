import { Router } from "express";
import multer from "multer";
import { z } from "zod";
import path from "path";
import fs from "fs";
import { callAI } from "../services/aiClient";
import { config } from "../config";

const uploadDir = path.resolve(config.uploadDir);
if (!fs.existsSync(uploadDir)) {
  fs.mkdirSync(uploadDir, { recursive: true });
}

const upload = multer({ dest: uploadDir });

const typedEvalSchema = z.object({
  questionId: z.number().int().positive(),
  questionType: z.enum(["mcq", "short", "descriptive", "math_step"]),
  classLevel: z.number().min(6).max(10),
  subjectId: z.number().int().positive(),
  medium: z.enum(["bangla", "english"]),
  chapterId: z.number().int().positive().optional(),
  answer: z.string().min(1),
  rubric: z.array(z.string()).optional(),
  expectedConcepts: z.array(z.string()).optional(),
  expectedAnswer: z.string().optional(),
});

export const evaluationsRouter = Router();

evaluationsRouter.post("/evaluations/typed", async (req, res) => {
  const parsed = typedEvalSchema.safeParse(req.body);
  if (!parsed.success) {
    return res.status(400).json({ error: parsed.error.flatten() });
  }

  const result = await callAI<{ score: number; confidence: number; feedback: string }>(
    "/evaluation/text",
    parsed.data,
  );

  res.json(result);
});

evaluationsRouter.post("/evaluations/image", upload.single("image"), async (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: "image is required" });
  }

  const result = await callAI<{ score: number; confidence: number; feedback: string }>(
    "/evaluation/image",
    { filePath: req.file.path, extractedText: "" },
  );

  res.json(result);
});

evaluationsRouter.post("/evaluations/voice", upload.single("audio"), async (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: "audio is required" });
  }

  const result = await callAI<{ score: number; confidence: number; transcript: string; feedback: string }>(
    "/evaluation/voice",
    { filePath: req.file.path, transcript: "" },
  );

  res.json(result);
});
