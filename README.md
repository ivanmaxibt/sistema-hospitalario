# 🏥 Sistema Hospitalario

Sistema desarrollado en **Python** utilizando **FastAPI** para la gestión de pacientes, médicos e internaciones.

El proyecto fue realizado como trabajo práctico aplicando conceptos de desarrollo de APIs REST.

---

# Tecnologías utilizadas

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- Requests
- JSON

---

# Funcionalidades

## API REST

- Alta de pacientes
- Consulta de pacientes
- Modificación de pacientes
- Eliminación de pacientes

- Alta de médicos
- Consulta de médicos
- Modificación de médicos
- Eliminación de médicos

- Alta de internaciones
- Consulta de internaciones
- Modificación de internaciones
- Eliminación de internaciones

---

# Seguridad

Las operaciones:

- POST
- PUT
- DELETE

se encuentran protegidas mediante Bearer Token.

---

# Persistencia

Los datos se almacenan en archivos JSON.

- pacientes.json
- medicos.json
- internaciones.json

---

# Cliente

Se desarrolló una aplicación de consola en Python que consume la API utilizando la librería Requests.

Permite:

- Gestionar pacientes
- Gestionar médicos
- Gestionar internaciones

Además registra las operaciones realizadas en:

```
logs.txt
```

---

# Instalación

## Clonar el proyecto

```bash
git clone https://github.com/ivanmaxibt/sistema-hospitalario.git
```

## Ingresar al proyecto

```bash
cd sistema-hospitalario
```

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecutar la API

Desde la carpeta **api**

```bash
uvicorn main:app --reload
```

La documentación estará disponible en:

```
http://127.0.0.1:8000/docs
```

---

# Ejecutar el cliente

Desde la carpeta **cliente**

```bash
python main.py
```

---

# Estructura del proyecto

```
hospital/

│
├── api/
│   ├── main.py
│   ├── auth.py
│   ├── models.py
│   ├── storage.py
│   ├── pacientes.py
│   ├── medicos.py
│   ├── internaciones.py
│   ├── pacientes.json
│   ├── medicos.json
│   └── internaciones.json
│
├── cliente/
│   ├── main.py
│   ├── menu.py
│   ├── crud.py
│   ├── api_client.py
│   ├── pacientes.py
│   ├── medicos.py
│   ├── internaciones.py
│   ├── logs.py
│   └── config.py
│
└── README.md
```

---

# Endpoints

## Pacientes

| Método | Endpoint |
|---------|----------|
| GET | /pacientes |
| GET | /pacientes/{id} |
| POST | /pacientes |
| PUT | /pacientes/{id} |
| DELETE | /pacientes/{id} |

## Médicos

| Método | Endpoint |
|---------|----------|
| GET | /medicos |
| GET | /medicos/{id} |
| POST | /medicos |
| PUT | /medicos/{id} |
| DELETE | /medicos/{id} |

## Internaciones

| Método | Endpoint |
|---------|----------|
| GET | /internaciones |
| GET | /internaciones/{id} |
| POST | /internaciones |
| PUT | /internaciones/{id} |
| DELETE | /internaciones/{id} |

---

# Autores

Integrantes del grupo:

- Maira Medina
- Rocío Ruiz Diaz
- Iván Maximiliano Bustos
- Andrés Chavez
- Facundo Ponce
---

# Licencia

Proyecto realizado con fines educativos.