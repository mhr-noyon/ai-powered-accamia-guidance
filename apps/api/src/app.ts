import express from "express";
import cors from "cors";
import helmet from "helmet";
import { apiRateLimiter } from "./middleware/rateLimit";
import { healthRouter } from "./routes/health";
import { curriculumRouter } from "./routes/curriculum";
import { ragRouter } from "./routes/rag";
import { testsRouter } from "./routes/tests";
import { evaluationsRouter } from "./routes/evaluations";
import { adminRouter } from "./routes/admin";

export function createApp() {
  const app = express();

  app.use(helmet());
  app.use(cors());
  app.use(express.json({ limit: "5mb" }));
  app.use(apiRateLimiter);

  app.use("/", healthRouter);
  app.use("/api/v1", curriculumRouter);
  app.use("/api/v1", ragRouter);
  app.use("/api/v1", testsRouter);
  app.use("/api/v1", evaluationsRouter);
  app.use("/api/v1", adminRouter);

  app.use((err: unknown, _req: express.Request, res: express.Response, _next: express.NextFunction) => {
    console.error(err);
    res.status(500).json({ error: "internal_server_error" });
  });

  return app;
}
