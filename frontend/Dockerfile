### Etapa 1: Build da aplicação
FROM node:20-alpine AS builder

# 1️⃣ Evita erros com dependências nativas
RUN apk add --no-cache libc6-compat python3 make g++ \
    && npm install -g pnpm

# 2️⃣ Define diretório de trabalho
WORKDIR /app

# 3️⃣ Copia apenas os arquivos necessários para dependências
COPY package.json pnpm-lock.yaml* ./

# 4️⃣ Instala dependências com cache inteligente
RUN pnpm install --frozen-lockfile

# 5️⃣ Copia o restante do código
COPY . .

# 6️⃣ Recompila lightningcss para evitar erro com next/font
RUN pnpm rebuild lightningcss

# 7️⃣ Gera o build da aplicação
RUN pnpm build

# === Etapa 2: Imagem leve para produção ===
FROM node:20-alpine AS runner

# 8️⃣ Cria usuário não-root por segurança
RUN addgroup -g 1001 -S appgroup && adduser -S appuser -G appgroup

# 9️⃣ Define diretório da aplicação
WORKDIR /app

ENV NODE_ENV=production

# 10️⃣ Copia apenas o necessário
COPY --from=builder /app/.next .next
COPY --from=builder /app/public public
COPY --from=builder /app/package.json ./
COPY --from=builder /app/node_modules ./node_modules

# 11️⃣ Permissões e usuário
USER appuser

# 12️⃣ Expõe porta padrão do Next.js
EXPOSE 3000

# 13️⃣ Comando de inicialização
CMD ["pnpm", "start"]
