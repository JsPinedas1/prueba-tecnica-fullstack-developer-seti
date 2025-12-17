# Prueba Técnica Backend – FastAPI (Windows)

Este proyecto corresponde a la prueba técnica de backend desarrollada en **Python 3.11** usando **FastAPI**, arquitectura tipo **MVC**, base de datos **PostgreSQL** y un enfoque limpio en separación de responsabilidades.

La aplicación permite la gestión de usuarios, fondos, suscripciones y transacciones, incluyendo notificaciones por correo y SMS.

## Requisitos

- Python 3.11
- pip
- PostgreSQL
- AWS CLI configurado (opcional, solo si se desea usar SNS)

### Definir variables de entorno

En la raiz del proyecto crear archivo local .env y definir variables con sus respectivos valores

```bash
APP_NAME
POSTGRES_HOST
POSTGRES_PORT
POSTGRES_DB
POSTGRES_USER
POSTGRES_PASSWORD
NOTIFICATION_PROVIDER
AWS_REGION
SNS_TOPIC_ARN
```

Para pruebas locales sin AWS, se recomienda
```bash
NOTIFICATION_PROVIDER=local
```

## Crear y activar entorno virtual

### Crear el entorno virtual

```bash
py -3.11 -m venv .venv
```

### Activar entorno

En CMD:

```bash
.\.venv\Scripts\activate
```

En PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

## Instalar dependencias

```bash
pip install -r requirements.txt
```

## Crear tablas

```bash
python -m app.create_tables
```

## Cargar datos semilla

```bash
python -m app.seed_data
```


## Ejecutar la API local

```bash
uvicorn app.main:app --reload
```

## FastAPI

### Quedará disponible en:

Swagger UI

```bash
http://127.0.0.1:8000/docs
```

Redoc

```bash
http://127.0.0.1:8000/redoc
```