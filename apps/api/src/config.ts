import dotenv from "dotenv";

dotenv.config({ path: process.env.NODE_ENV === "test" ? ".env.test" : ".env" });

export const config = {
  port: Number(process.env.API_PORT || 4000),
  dbUrl: process.env.DATABASE_URL || "",
  aiServiceUrl: process.env.AI_SERVICE_URL || "http://localhost:8000",
  storageDir: process.env.STORAGE_DIR || "./storage",
  uploadDir: process.env.UPLOAD_DIR || "./storage/uploads",
  rateLimitPerMinute: Number(process.env.RATE_LIMIT_PER_MINUTE || 60),
};
