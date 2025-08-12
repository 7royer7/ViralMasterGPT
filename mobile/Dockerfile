# mobile/Dockerfile
# Etapa 1: Construir la app Flutter
FROM mobile-flutter-builder as builder

WORKDIR /app

# Copia solo el pubspec.yaml
COPY ./viralmastergpt_app/pubspec.yaml .

# Instala dependencias
RUN flutter pub get

# Copia todo el proyecto
COPY ./viralmastergpt_app .

# Construye la app web
RUN flutter build web --release

# Etapa 2: Servir con Nginx
FROM nginx:alpine

# Copia la configuración de Nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copia el build de Flutter desde el builder
COPY --from=builder /app/build/web /usr/share/nginx/html

# Puerto
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]