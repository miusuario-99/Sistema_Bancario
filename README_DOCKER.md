# Sistema Bancario - Docker

## 1. Descripción del proyecto

Sistema bancario desarrollado con Python y Django.
El proyecto utiliza Docker para ejecutar la aplicación
web y su base de datos MySQL en contenedores independientes.

## 2. Tecnologías utilizadas

- Python 3.13
- Django 5.2.16
- Django REST Framework 3.18.3
- MySQL 8.4
- Docker Desktop
- Docker Compose
- Gunicorn
- WhiteNoise

## 3. Arquitectura

El sistema está compuesto por dos servicios:

### Web
- Aplicación Django.
- Servidor Gunicorn.
- API REST.
- Archivos estáticos gestionados con WhiteNoise.

### Base de datos
- MySQL 8.4.
- Volumen persistente Docker.
- Base de datos independiente del entorno local.

## 4. Archivos Docker

- Dockerfile: construcción de la imagen Django.
- compose.yaml: definición de servicios.
- .dockerignore: exclusión de archivos innecesarios.
- .env.docker: variables de entorno locales.
- banco/settings_docker.py: configuración Django para Docker.

## 5. Ejecución del proyecto

Desde PowerShell, en la carpeta raíz:

    docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker up -d --build

## 6. Migraciones

    docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker exec web python manage.py migrate

## 7. Archivos estáticos

    docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker exec web python manage.py collectstatic --noinput

## 8. Verificación

    docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker ps

    docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker exec web python manage.py check

## 9. Pruebas de la API REST

Endpoint:

    http://localhost:8000/api/clientes/

| Método | Operación | Resultado |
|--------|-----------|-----------|
| GET | Consultar clientes | 200 OK |
| POST | Registrar cliente | 201 Created |
| PATCH | Actualización parcial | 200 OK |
| PUT | Actualización completa | 200 OK |
| DELETE | Eliminación física bloqueada | 405 Method Not Allowed |

## 10. Seguridad

- Autenticación mediante sesiones.
- Permisos según grupos de usuarios.
- Validaciones mediante serializers.
- Eliminación física de clientes deshabilitada.
- Variables sensibles fuera de la imagen Docker.

## 11. Persistencia

MySQL utiliza un volumen Docker llamado:

    banco_mysql_data

Esto permite conservar los datos cuando se recrea el contenedor.

## 12. Estado del proyecto

Aplicación ejecutándose correctamente en Docker.

API REST conectada a MySQL y operaciones principales verificadas.