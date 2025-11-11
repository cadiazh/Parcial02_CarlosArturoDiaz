# Parcial 02 
---
## 🚀 Descripción del microservicio

se implementa un **microservicio en FastAPI** que recibe un número entero por la URL y devuelve una respuesta en formato **JSON** con la siguiente información:

- El número recibido
- Su factorial
- Una etiqueta que indica si el numero es "par" o "impar"

---

## Cómo ejecutarlo

1. Crear y activar entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
2. Instala dependecias:
    pip install -r requirements.txt
3. Ejecuta el servidor:
    python -m uvicorn main:app --reload
4. Abre la url:
    http://127.0.0.1:8000/factorial/5

## como comunicarlo con otro servicio

Si este microservicio necesitara guardar el historial de cálculos en una base de datos externa,
agregaría un segundo microservicio llamado History Service.

Mi microservicio actual enviaría los datos del número, su factorial y la etiqueta mediante una petición POST a ese servicio,
que se encargaría de almacenarlos.

De esta forma, el cálculo seguiría funcionando igual, pero también se mantendría un registro de cada operación sin afectar la respuesta al usuario.