import rateLimit from "express-rate-limit";
import { config } from "../config";

export const apiRateLimiter = rateLimit({
  windowMs: 60 * 1000,
  max: config.rateLimitPerMinute,
  standardHeaders: true,
  legacyHeaders: false,
  message: {
    error: "Too many requests",
    note: "Open mode enabled, but protected by rate limits",
  },
});
