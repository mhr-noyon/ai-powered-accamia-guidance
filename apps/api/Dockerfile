FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
COPY apps/api/package*.json ./apps/api/
COPY packages/shared-types/package*.json ./packages/shared-types/
COPY packages/shared-schemas/package*.json ./packages/shared-schemas/

RUN npm install

COPY . .

WORKDIR /app/apps/api

EXPOSE 4000
CMD ["npm", "run", "dev"]
