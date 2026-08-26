# Proyecto Software Ágil

Repositorio de la Guía de Laboratorio Nº 01 sobre metodologías tradicionales, metodologías ágiles y aplicación del Manifiesto Ágil.

## Arquitectura

Cliente Next.js → API FastAPI → Base de datos PostgreSQL.

## Estructura

- `backend/`: ejemplo mínimo de API con FastAPI.
- `frontend/`: indicaciones para iniciar el cliente con Next.js.
- `docs/`: documentación de la arquitectura.
- `comparativa.md`: cuadro comparativo solicitado.
- `manifiesto.md`: tres principios ágiles aplicados al comercio electrónico.

## Ejecución del backend

```bash
cd backend
python -m venv .venv
pip install -r requirements.txt
uvicorn main:app --reload
```

La API quedará disponible en `http://127.0.0.1:8000` y su documentación en `/docs`.