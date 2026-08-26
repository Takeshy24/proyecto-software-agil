# Arquitectura preliminar

## Flujo

Cliente Next.js → API REST FastAPI → PostgreSQL.

## Responsabilidades

- **Next.js:** experiencia de usuario, navegación, catálogo y carrito.
- **FastAPI:** reglas de negocio, autenticación, validación y endpoints.
- **PostgreSQL:** usuarios, productos, pedidos, pagos y auditoría.

## Beneficios para un enfoque ágil

La separación permite desarrollar y probar historias de usuario como incrementos verticales. Cada sprint puede entregar una función completa, obtener retroalimentación y ajustar el backlog sin reconstruir el sistema entero.
