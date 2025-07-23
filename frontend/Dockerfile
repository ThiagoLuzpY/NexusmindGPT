### Etapa 1: Build da aplicação
FROM node:20-alpine AS builder

# 1️⃣ Evita erros com dependências nativas e instala pnpm globalmente
RUN apk add --no-cache libc6-compat python3 make g++ \
    && npm install -g pnpm

# 2️⃣ Define diretório de trabalho
WORKDIR /app

# 3️⃣ Copia apenas arquivos essenciais para instalar dependências
COPY package.json pnpm-lock.yaml* ./

# 4️⃣ Instala dependências
RUN pnpm install --frozen-lockfile

# 5️⃣ Copia o restante da aplicação
COPY . .

# 6️⃣ Recompila lightningcss para evitar erro com next/font
RUN pnpm rebuild lightningcss

# 7️⃣ Gera o build da aplicação Next.js
RUN pnpm build

# === Etapa 2: Imagem final otimizada para produção ===
FROM node:20-alpine AS runner

# 8️⃣ Instala apenas o necessário para rodar pnpm e a app
RUN apk add --no-cache libc6-compat \
    && npm install -g pnpm

# 9️⃣ Cria usuário seguro para rodar o app
RUN addgroup -g 1001 -S appgroup && adduser -S appuser -G appgroup

# 10️⃣ Define diretório de trabalho
WORKDIR /app

ENV NODE_ENV=production

# 11️⃣ Copia artefatos do build
COPY --from=builder /app/.next .next
COPY --from=builder /app/public public
COPY --from=builder /app/package.json ./
COPY --from=builder /app/node_modules ./node_modules

# 12️⃣ Define usuário não-root para segurança
USER appuser

# 13️⃣ Expõe porta padrão
EXPOSE 3000

# 14️⃣ Comando de inicialização
CMD ["pnpm", "start"]
