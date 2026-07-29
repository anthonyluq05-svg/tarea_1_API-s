# Sistema de Gestión de Usuarios

## Descripción del proyecto

Este proyecto consiste en el desarrollo de una aplicación web utilizando **Flask**, que implementa un CRUD (Create, Read, Update y Delete) completo de usuarios. Además, incluye una API REST que retorna información en formato JSON y una página que consume dicha API utilizando **HTMX**, permitiendo actualizar el contenido sin recargar completamente la página.

La aplicación utiliza **SQLite** como base de datos y sigue una arquitectura organizada por capas para facilitar el mantenimiento y la separación de responsabilidades.

---

## Tecnologías utilizadas

- Python 3
- Flask
- SQLite
- Jinja2
- HTMX
- Bootstrap 5
- UV

---

## Estructura del proyecto

```text
tarea_1_APIS/
│
├── app/
│   ├── database/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── services/
│   ├── statics/
│   ├── templates/
│   └── utils/
│
├── main.py
├── pyproject.toml
├── README.md
└── uv.lock
```

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/anthonyluq05-svg/tarea_1_API-s.git
```

Ingresar al proyecto:

```bash
cd TAREA_1_APIS
```

---

### 2. Crear el entorno virtual con UV

```bash
uv venv
```

---

### 3. Instalar las dependencias

```bash
uv add flask
uv add dotenv
```

---

### 4. Configurar las variables de entorno

Crear un archivo llamado `.env` en la raíz del proyecto con el siguiente contenido:

```env
DATABASE_URL=database/users.db
```

> Si la ruta de la base de datos es diferente en tu proyecto, reemplázala por la correspondiente.

---

### 5. Inicializar la base de datos

```bash
uv run python -m app.database.init_db
```

---

### 6. Ejecutar el proyecto

```bash
uv run flask --app main run
```

Abrir el navegador y acceder a:

```
http://127.0.0.1:5000/
```

---

# Funcionalidades

## CRUD de usuarios

- Listar usuarios.
- Crear usuarios.
- Editar usuarios.
- Eliminar usuarios.
- Ver el detalle de un usuario.

---

## API REST

### Obtener todos los usuarios

```
GET /api/users
```

### Obtener un usuario por ID

```
GET /api/users/<id>
```

### Buscar usuarios por nombre

```
GET /api/users/search?given_name=Juan
```

---

## Consumo de la API con HTMX

La aplicación incluye una página que consume los endpoints de la API mediante **HTMX**, permitiendo actualizar el contenido dinámicamente sin recargar la página.

---

# Arquitectura utilizada

El proyecto sigue una arquitectura por capas para separar las responsabilidades de cada componente.

```text
Cliente
    │
    ▼
Templates (Jinja2)
    │
    ▼
Routes (Blueprints)
    │
    ▼
Repositories
    │
    ▼
SQLite
```

### Descripción de las capas

- **Templates:** contienen las vistas desarrolladas con Jinja2 que representan la interfaz de usuario.
- **Routes:** gestionan las solicitudes HTTP y definen los endpoints de la aplicación.
- **Repositories:** encapsulan las consultas SQL y el acceso a la base de datos.
- **Database:** almacena la información de los usuarios mediante SQLite.

Esta organización permite mantener una separación clara entre la interfaz, la lógica de negocio y el acceso a los datos, facilitando el mantenimiento y la escalabilidad del proyecto.

---

# Repositorio

https://github.com/anthonyluq05-svg/tarea_1_API-s

---

# Autor

**Anthony Luque**

# capturas del funcionamiento

<img width="1237" height="786" alt="image" src="https://github.com/user-attachments/assets/3ea8e931-b926-4800-93f7-8cbd1377ea3a" />

<img width="1226" height="741" alt="image" src="https://github.com/user-attachments/assets/b3b6c867-0e8c-42e2-8a6f-8b890b263610" />

<img width="1212" height="795" alt="image" src="https://github.com/user-attachments/assets/5bb5f623-97c8-4da5-b6f6-965ca01901b3" />

<img width="1230" height="548" alt="image" src="https://github.com/user-attachments/assets/66b282af-4c5b-4d83-8e48-b11a5242b373" />

<img width="452" height="377" alt="image" src="https://github.com/user-attachments/assets/ccd3f6ee-91f8-41ab-86e8-a3863ff8d681" />

