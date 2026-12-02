import { Router } from "express";

export const curriculumRouter = Router();

curriculumRouter.get("/classes", (_req, res) => {
  res.json([
    { classLevel: 6, label: "Class 6" },
    { classLevel: 7, label: "Class 7" },
    { classLevel: 8, label: "Class 8" },
    { classLevel: 9, label: "Class 9" },
    { classLevel: 10, label: "Class 10" },
  ]);
});

curriculumRouter.get("/subjects", (_req, res) => {
  res.json([
    { id: 1, name: "General Science" },
    { id: 2, name: "Mathematics" },
    { id: 3, name: "Bangla" },
    { id: 4, name: "English" },
  ]);
});
