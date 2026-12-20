FROM mcr.microsoft.com/playwright:v1.66.0-noble

USER root
WORKDIR /workspace
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run typecheck && chown -R pwuser:pwuser /workspace
USER pwuser

CMD ["npm", "test"]
