# Arquitectura preliminar

## Flujo

Cliente Next.js → API REST FastAPI → PostgreSQL.

## Responsabilidades

- **Next.js:** experiencia de usuario, navegación, catálogo y carrito.
- **FastAPI:** reglas de negocio, autenticación, validación y endpoints.
- **PostgreSQL:** usuarios, productos, pedidos, pagos y auditoría.

## Beneficios para un enfoque ágil

La separación permite desarrollar y probar historias de usuario como incrementos verticales. Cada sprint puede entregar una función completa, obtener retroalimentación y ajustar el backlog sin reconstruir el sistema entero.

## ¿Por qué esta arquitectura se beneficia de una metodología Ágil?

### Separación por capas

Cada parte del sistema funciona de manera independiente. Esto permite modificar el frontend, el backend o la base de datos sin afectar completamente el resto del proyecto.

### Entregas incrementales

Las funcionalidades pueden desarrollarse por partes. Por ejemplo, primero el registro de productos, luego el carrito de compras y posteriormente el módulo de pedidos.

### Adaptación rápida

Si cambian los requisitos del cliente, es posible realizar modificaciones en una parte del sistema sin tener que rehacer todo el proyecto.

### Pruebas continuas

Cada componente puede probarse de manera independiente durante el desarrollo, lo que facilita detectar errores de forma temprana.

### Menor riesgo

Si una funcionalidad necesita cambiar o ser reemplazada, el resto del sistema puede seguir funcionando sin afectar el proyecto completo.

---

## Conclusión

La arquitectura basada en Next.js, FastAPI y PostgreSQL favorece el uso de metodologías ágiles porque facilita la colaboración, la adaptación a los cambios, las entregas continuas y el desarrollo por incrementos.
