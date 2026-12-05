# Sistema Bancario

Aplicación web desarrollada con **Python y Django** para la administración de clientes, cuentas bancarias y operaciones financieras. Incluye control de movimientos, reportes, auditoría y medidas de seguridad.

> **Proyecto demostrativo de portafolio.** No está diseñado ni certificado para administrar dinero real ni para operar como una entidad financiera.

## Descripción

El Sistema Bancario permite gestionar las operaciones habituales de una aplicación bancaria de demostración desde una interfaz web.

El proyecto fue desarrollado utilizando Django y una arquitectura organizada por aplicaciones para separar las responsabilidades de cada módulo.

## Funcionalidades principales

- Gestión de clientes.
- Administración de cuentas bancarias.
- Registro de depósitos.
- Registro de retiros.
- Transferencias entre cuentas.
- Consulta del historial de movimientos.
- Panel principal con información y estadísticas.
- Generación de reportes.
- Registro de auditoría de operaciones.
- Control de acceso mediante usuarios y roles.
- Validaciones para proteger la integridad de las operaciones.
- Mecanismos de idempotencia para evitar duplicar operaciones ante solicitudes repetidas.

## Capturas de pantalla

### Panel principal

![Dashboard](docs/img/dashboard.png)

### Gestión de clientes

![Clientes](docs/img/clientes.png)

### Gestión de cuentas

![Cuentas](docs/img/cuentas.png)

### Depósitos

![Depósitos](docs/img/deposito.png)

### Retiros

![Retiros](docs/img/retiro.png)

### Transferencias

![Transferencias](docs/img/transferencia.png)

### Historial de movimientos

![Historial](docs/img/historial.png)

### Reportes

![Reportes](docs/img/reportes.png)

### Auditoría

![Auditoría](docs/img/auditoria.png)

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Lenguaje de programación |
| Django 5.2.16 | Framework web |
| MySQL | Base de datos configurada para desarrollo local |
| SQLite | Base de datos utilizada en PythonAnywhere |
| HTML y CSS | Estructura y presentación |
| JavaScript | Funcionalidad en el navegador |
| Bootstrap | Diseño de interfaces |
| Bootstrap Icons | Iconografía |
| ReportLab | Generación de documentos PDF |
| OpenPyXL | Exportación y manejo de archivos Excel |
| Pillow | Procesamiento de imágenes |
| django-axes | Protección frente a intentos repetidos de autenticación |

## API REST

El proyecto incorpora una API REST desarrollada con Django REST Framework para la gestión de clientes.

### Endpoint

```text
/api/clientes/
```

### Operaciones verificadas

| Método HTTP | Operación | Resultado |
|---|---|---|
| GET | Consultar clientes | 200 OK |
| POST | Registrar clientes | 201 Created |
| PUT | Actualizar un cliente | 200 OK |
| PATCH | Actualizar parcialmente | 200 OK |
| DELETE | Eliminación física deshabilitada | 405 Method Not Allowed |

### Seguridad de la API

- Autenticación mediante sesiones de Django.
- Control de permisos según grupos de usuarios.
- Validación de datos mediante serializers.
- Acceso diferenciado para Administrador, Cajero y Supervisor.
- Eliminación física de clientes deshabilitada.

## Evidencias de pruebas de la API REST

Se realizaron pruebas funcionales utilizando Postman para verificar las operaciones HTTP de la API REST.

| Método | Operación | Resultado HTTP |
|---|---|---|
| GET | Listar clientes | 200 OK |
| POST | Registrar cliente | 201 Created |
| PATCH | Actualización parcial | 200 OK |
| PUT | Reemplazo completo | 200 OK |
| DELETE | Eliminación física | 405 Method Not Allowed |

### Validaciones realizadas

- Consulta y registro de clientes.
- Actualización parcial y completa de información.
- Autenticación mediante sesiones y protección CSRF.
- Control de permisos de acceso.
- Protección de registros mediante la deshabilitación de la eliminación física.

La operación DELETE devuelve HTTP 405 e indica que debe utilizarse el procedimiento de desactivación del cliente.

**Herramienta de pruebas:** Postman.

## Ejecución con Docker

El proyecto también puede ejecutarse mediante Docker y Docker Compose, utilizando contenedores independientes para Django y MySQL.

### Tecnologías utilizadas

- Docker Desktop.
- Docker Compose.
- Python 3.13.
- Django 5.2.16.
- MySQL 8.4.
- Gunicorn.
- WhiteNoise.

### Arquitectura

El entorno Docker utiliza dos servicios:

| Servicio | Descripción |
|---|---|
| web | Aplicación Django ejecutada mediante Gunicorn |
| db | Base de datos MySQL 8.4 |

Los datos de MySQL se conservan mediante un volumen persistente de Docker.

### Archivos de configuración

- `Dockerfile`: construcción de la imagen de Django.
- `compose.yaml`: configuración de los contenedores.
- `.dockerignore`: exclusión de archivos innecesarios.
- `.env.docker`: variables de entorno locales.
- `banco/settings_docker.py`: configuración específica para Docker.

### Iniciar el proyecto

Desde PowerShell, en la carpeta raíz del proyecto:

```powershell
docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker up -d --build
```

### Aplicar migraciones

```powershell
docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker exec web python manage.py migrate
```

### Crear usuario administrador

```powershell
docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker exec web python manage.py createsuperuser
```

### Verificar los servicios

```powershell
docker compose -f .\banco\compose.yaml --env-file .\banco\.env.docker ps
```

### Acceder a la aplicación

- Aplicación web: http://localhost:8000/
- API REST: http://localhost:8000/api/clientes/
- Administración: http://localhost:8000/admin/

**Nota de seguridad:** el archivo `.env.docker` contiene variables de configuración locales y no debe publicarse en GitHub. Esta configuración Docker está destinada al entorno de desarrollo y demostración.

## Estructura del proyecto

```text
Sistema_Bancario/
│
├── auditoria/
├── banco/
├── clientes/
├── cuentas/
├── movimientos/
├── reportes/
├── usuarios/
│
├── docs/
│   └── img/
│
├── static/
├── templates/
│
├── manage.py
├── requirements.txt
├── requirements_pythonanywhere.txt
├── Procfile
└── README.md
```

## Instalación y ejecución local

### Requisitos

- Python 3.
- MySQL Server.
- Git.
- pip.

### 1. Clonar el repositorio

```bash
git clone https://github.com/miusuario-99/Sistema_Bancario.git
cd Sistema_Bancario
```


### 2. Crear un entorno virtual

En Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configurar la base de datos

La configuración local `banco/settings.py` utiliza MySQL.

1. Crea una base de datos llamada `banco_db` en MySQL.
2. Crea un archivo `.env` en la raíz del proyecto.
3. Configura estas variables con tus propios valores:

```env
SECRET_KEY=coloca_aqui_una_clave_secreta
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DB_PASSWORD=tu_contrasena_mysql
```

La conexión utiliza el usuario `root`, el servidor `localhost` y el puerto `3306`.

**Importante:** no publiques el archivo `.env`, contraseñas ni claves secretas en GitHub.

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Crear un usuario administrador

```bash
python manage.py createsuperuser
```

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abre en el navegador:

```text
http://127.0.0.1:8000/
```

## Pruebas

Se ejecutaron pruebas automatizadas sobre el módulo de movimientos bancarios:

```bash
python manage.py test movimientos --settings=banco.settings_pythonanywhere -v 2
```

**Resultado verificado:**

- 56 pruebas ejecutadas correctamente.
- 0 pruebas fallidas.
- 1 prueba omitida.

La prueba omitida corresponde a transferencias concurrentes que requieren la funcionalidad `select_for_update`, no disponible en SQLite.

Por esta razón, los resultados obtenidos no validan la concurrencia entre operaciones simultáneas. Esta funcionalidad debe probarse en un entorno de pruebas con un motor de base de datos que admita bloqueos de filas.

## Despliegue en PythonAnywhere

El despliegue utiliza la configuración:

```text
banco.settings_pythonanywhere
```

Esta configuración hereda del módulo `banco.settings_demo` y utiliza SQLite.

Para aplicar migraciones en ese entorno:

```bash
python manage.py migrate --settings=banco.settings_pythonanywhere
```

Para comprobar la configuración:

```bash
python manage.py check --settings=banco.settings_pythonanywhere
```



Para recopilar archivos estáticos:

```bash
python manage.py collectstatic --noinput --settings=banco.settings_pythonanywhere
```

La configuración WSGI de PythonAnywhere debe apuntar a `banco.settings_pythonanywhere`.


**Nota sobre la base de datos:** SQLite es adecuado para esta demostración, pero tiene limitaciones para escenarios de concurrencia. No se presenta este despliegue como una plataforma bancaria de producción.


## Seguridad y buenas prácticas




El proyecto incorpora diferentes mecanismos orientados a proteger las operaciones y los datos:

- Validación de operaciones bancarias.
- Uso de transacciones de base de datos.
- Registro de auditoría.
- Control de acceso por usuarios y roles.
- Protección frente a solicitudes repetidas mediante idempotencia.
- Configuración de seguridad para el despliegue.


Estas funcionalidades forman parte de un proyecto demostrativo y no sustituyen una auditoría de seguridad, certificación ni evaluación de cumplimiento financiero.

## Autor


**Alberto Justo Garrafa Samamé**

Proyecto desarrollado como parte de un portafolio de programación web con Python y Django.
