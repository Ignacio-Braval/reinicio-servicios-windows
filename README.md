# Automatización de Reinicio de Servicios Windows ⚙️

Este script demuestra cómo automatizar la **ejecución remota de scripts PowerShell en servidores Windows** desde una pipeline CI/CD (por ejemplo, Bitbucket Pipelines o Jenkins).

## 🧠 Descripción
El código se conecta a un servidor remoto, copia un archivo `.ps1` y lo ejecuta para realizar tareas como reinicio de servicios o mantenimiento preventivo.

## 🔒 Seguridad
- No se almacenan credenciales en el código fuente.
- Se utilizan variables de entorno:  
  `WIN_HOST`, `WIN_USERNAME`, `WIN_PASSWORD`
- La dirección IP y rutas han sido anonimizadas.

## 🚀 Tecnologías
- Python (subprocess, logging)
- PowerShell
- Bitbucket Pipelines / Windows Server

## 💼 Propósito
Ejemplo de automatización real incluido en mi portafolio, orientado a operaciones DevOps y mantenimiento de infraestructura Windows.
