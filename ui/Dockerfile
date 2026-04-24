FROM node:20-alpine AS build
ARG PROJECT_NAME
WORKDIR /app

COPY ${PROJECT_NAME}/package*.json ./
RUN npm install --legacy-peer-deps
COPY ${PROJECT_NAME}/ .

RUN npx ng build --configuration=production

RUN echo "Contenido de la carpeta dist:" && ls -R dist

RUN mkdir -p /app/final-dist && \
    CP_PATH=$(find dist -name index.html | head -n 1 | xargs dirname) && \
    cp -r ${CP_PATH}/* /app/final-dist/

FROM nginx:alpine
WORKDIR /usr/share/nginx/html
RUN rm -rf ./*
COPY --from=build /app/final-dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]