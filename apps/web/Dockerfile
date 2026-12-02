FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
COPY apps/web/package*.json ./apps/web/
COPY packages/shared-types/package*.json ./packages/shared-types/
COPY packages/shared-schemas/package*.json ./packages/shared-schemas/

RUN npm install

COPY . .

WORKDIR /app/apps/web

EXPOSE 3000
CMD ["npm", "run", "dev"]
