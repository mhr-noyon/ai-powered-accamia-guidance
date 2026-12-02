import { Router } from "express";
import multer from "multer";
import path from "path";
import fs from "fs";
import { config } from "../config";
import { callAI } from "../services/aiClient";

const uploadDir = path.resolve(config.uploadDir, "materials");
if (!fs.existsSync(uploadDir)) {
  fs.mkdirSync(uploadDir, { recursive: true });
}

const upload = multer({ dest: uploadDir });

export const adminRouter = Router();

adminRouter.post("/admin/materials/upload", upload.single("file"), (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: "file is required" });
  }

  const classLevel = Number(req.body.classLevel || 8);
  const subjectId = Number(req.body.subjectId || 1);
  const chapterId = Number(req.body.chapterId || 1);
  const medium = req.body.medium === "english" ? "english" : "bangla";
  const topic = req.body.topic || null;
  const sourceType = req.body.sourceType || "govt_textbook";
  const bookName = req.body.bookName || req.file.originalname;

  callAI<{ status: string; next: string[] }>("/ingestion/run", {
    filePath: req.file.path,
    classLevel,
    subjectId,
    medium,
    chapterId,
    topic,
    sourceType,
    bookName,
  })
    .then((ingestion) => {
      res.status(202).json({
        message: "File accepted for ingestion",
        filePath: req.file.path,
        status: ingestion.status,
        pipeline: ingestion.next,
      });
    })
    .catch((error) => {
      res.status(502).json({
        error: "ingestion_start_failed",
        detail: error instanceof Error ? error.message : "Unknown error",
      });
    });
});

adminRouter.get("/admin/ingestion-status", (_req, res) => {
  res.json({
    jobs: [],
  });
});
