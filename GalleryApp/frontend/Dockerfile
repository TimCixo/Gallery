FROM node:lts-alpine AS build
WORKDIR /app

COPY GalleryApp/frontend/package*.json ./
RUN npm ci

COPY GalleryApp/frontend/ ./
RUN npm run build

FROM nginx:alpine AS runtime
COPY GalleryApp/frontend/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80
