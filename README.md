# Tarea01_Flask_Cibertec_Python_API_Developer

Sistema de gestión de usuarios desarrollado con **Flask**, **SQLAlchemy**, **Jinja2 Templates**, **HTMX** y endpoints, estructurado siguiendo buenas prácticas de arquitectura modular.

## Descripción del Proyecto
Este proyecto implementa una aplicación web completa para la administración de usuarios,cumpliendo con la separación de responsabilidades (controladores, repositorios, modelos, base de datos) y consumo dinámico desde el frontend mediante tecnologías ligeras.

## Cómo Instalar las Dependencias
Para instalar las dependecias del proyecto en tu entorno local se utiliza la herramienta UV ejecutando el siguiente comando en la terminal desde la raíz del proyecto.
En la terminal colocamos el siguiente código: uv sync.

## Cómo crear el entorno virtual con UV
Para inicializar y crear el entorno virtual del proyecto utilizando UV desde la terminal en la raíz del repositorio, ejecuta los siguientes comandos: uv venv.

## Cómo ejecutar el proyecto
Para poner en marcha la aplicación web de Flask de manera local, ejecuta el siguiente comando desde la terminal en la raíz del proyecto: uv run main.py

## Explicación breve de la arquitectura
El proyecto emplea una arquitectura modular de Flask y separación por capas. Se divide en modelos ORM (user.py), repositorios para la lógica de datos, rutas tradicionales y API JSON, e interfaces visuales mediante Jinja2 y HTMX.

