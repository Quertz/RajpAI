FROM node:18-alpine

WORKDIR /app

# Kopírování package files
COPY package*.json ./

# Instalace závislostí
RUN npm install

# Kopírování zdrojového kódu
COPY . .

EXPOSE 3000

CMD ["npm", "start"]
