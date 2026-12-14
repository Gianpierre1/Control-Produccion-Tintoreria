# Opción A: botón RFID PPS reutilizable, cosido temporalmente

> **Estado:** sección lista para insertar en la propuesta o en la presentación (2026-12-14). Es **una de las alternativas** que se están evaluando; no es la decisión final.
> **[VERIFICAR]** marca datos que vienen de proveedores o de la planta y deben probarse. **[ABIERTO]** marca lo que falta decidir.
> Contexto general y flujo completo: `00-propuesta-trazabilidad.md`.

## 1. Resumen

Cada prenda lleva, durante la producción, un **botón RFID UHF encapsulado en PPS**, cosido temporalmente con una botonera automática. El botón se **lee en los puntos de control**, se **retira en acabados** (antes del empaque final) y se **reutiliza** en otra orden. La prenda sale al cliente **sin ningún chip**.

**Por qué esta opción.** Hialpesa trabaja como manufacturera (*full package*) para clientes internacionales: la prenda terminada no puede llevar chips permanentes, ni etiquetas cosidas fijas o termoselladas. El botón de ciclo cerrado cumple esa restricción y su costo se reparte en muchos usos.

## 2. Alcance

- **Áreas:** costura, lavandería industrial y estampado.
- **Retiro:** acabados.
- **Granularidad:** prenda por prenda.
- **Lectura en lavandería y estampado:** solo **entrada y salida** de cada proceso (no se lee dentro de las máquinas).

## 3. Flujo

| # | Paso | Dónde | Qué registra el sistema |
|---|---|---|---|
| 1 | Se arman paquetes de piezas con ticket QR | Corte | Orden, paquete, tamaño (de la orden) |
| 2 | **Colocación del botón** con botonera automática, al inicio de la línea, en una zona oculta o margen de costura, con 6–8 puntadas de hilo de cadeneta contrastante. **[VERIFICAR]** *3–6 s por prenda; 500–800 prendas/hora* | Inicio de línea (operación común a todos los estilos) | Se lee el botón y se crea la prenda; se abre la asignación botón ↔ prenda ↔ paquete |
| 3 | Operaciones de costura | Líneas | Operaciones y eficiencia (tablets, ya diseñado) |
| 4 | **Armado de paquetes de salida**: cada prenda pasa una a una por una antena apantallada | Salida de costura | Conteo automático contra el tamaño de la orden |
| 5 | Entrada y salida de lavandería | Lavandería | Qué prendas entraron y salieron |
| 6 | Entrada y salida de estampado | Estampado | Qué prendas entraron y salieron |
| 7 | **Retiro**: se corta el hilo (2–3 s), se recupera el botón, se lee y se desvincula | Acabados, antes del empaque | Se cierra la asignación; el botón vuelve al pool |
| 8 | **Control de salida** (lectura de seguridad) | Despacho | Alerta si alguna prenda sale con chip |

## 4. Modelo de datos

El identificador del chip **ya no identifica la prenda**: identifica el botón, que se reutiliza.

| Entidad | Campos principales |
|---|---|
| `prenda` | id, orden, color, talla, paquete de origen, paquete de salida, creada en el etiquetado |
| `tag` | EPC, estado (disponible, en uso, en revisión, baja), contador de usos, fecha de alta |
| `asignacion_tag` | tag, prenda, inicio, fin (nulo mientras esté en la prenda) |
| `lectura` | EPC, lector, hora, evento idempotente |
| `paquete_salida` | id, orden, lista de prendas, hora de cierre |

Regla central: **un tag solo puede tener una asignación abierta a la vez**. El retiro cierra la asignación; una nueva lectura de un tag con asignación abierta en otra orden genera una alerta.

## 5. Puntos de lectura

| Punto | Equipo | Función |
|---|---|---|
| Botonera (inicio de línea) | Lector pequeño junto a la botonera **[ABIERTO: ubicación]** | Vincula el botón a la prenda al colocarlo |
| Estación de armado | Antena apantallada + PC o tablet + impresora | Conteo y cierre del paquete de salida |
| Entrada y salida de lavandería | Portal o mesa de lectura | Entró y salió |
| Entrada y salida de estampado | Portal o mesa de lectura | Entró y salió |
| Estación de retiro (acabados) | Lector de mesa | Desvincula y devuelve al pool |
| Control de salida | Portal o lector en despacho | Detecta chips que no se retiraron |

Frecuencia: UHF EPC Gen2 **[VERIFICAR]** la banda autorizada en Perú con el MTC antes de comprar lectores.

## 6. Ventajas

- La prenda sale al cliente sin chip ni marca permanente.
- **Costo repartido:** el mismo botón se usa en muchas órdenes (el número de usos debe medirse).
- El botón rígido PPS tolera agua, químicos, centrifugado y calor **[VERIFICAR]**, y tiene un tamaño que facilita la lectura.
- La colocación y el retiro son rápidos si se confirman los tiempos.
- El pool se controla con una asignación por orden, así que se detecta lo que no vuelve.

## 7. Riesgos y pruebas necesarias

| Riesgo | Qué probar o cómo mitigarlo |
|---|---|
| **Agujeros visibles** tras retirar el botón (tejidos delicados o claros) | Prueba en los tejidos más sensibles, con revisión de calidad después del retiro |
| **Cadeneta que se suelta** si se rompe un punto | Probar la resistencia con el centrifugado y el ciclo más duro |
| **El botón daña otras prendas o la máquina** (tambor, centrífuga) | Prueba en la lavandería real, con la máquina que más carga lleva |
| **Marca del botón en la tela** por presión (secado, horno, estampado) | Revisar la zona oculta elegida tras cada proceso |
| **Botones que no vuelven** (pérdidas, o se quedan en la prenda) | Alerta por asignación abierta; control de salida; conteo de tags por orden |
| **Desgaste del botón** | Contador de usos y retiro del botón antes de que falle |
| **Retiro que corta la tela** | Herramienta adecuada y formación; incluir el retiro como criterio de aceptación |
| **La botonera no admite un lector al lado** | Verificar con el fabricante o probar con un lector externo |
| **Tamaño del pool mal calculado** | Calcular con la producción real (ver §8) |

## 8. Cantidad de botones (cómo se calcula)

`botones necesarios ≈ producción diaria × días entre etiquetado y retiro + reserva para pérdidas y revisión`

**[ABIERTO]** Faltan la producción diaria y los días de ciclo desde costura hasta acabados. Con esas dos cifras se calcula el pool y el costo de compra.

## 9. Lo que hay que confirmar antes de decidir

- [ ] Ficha del botón PPS: tamaño, grosor, chip, alcance de lectura, proveedor y precio.
- [ ] Temperaturas y tiempos reales de secado, horno de estampado y centrifugado.
- [ ] Tejidos delicados para la prueba de agujeros.
- [ ] Lector junto a la botonera: viabilidad.
- [ ] Producción diaria y días de ciclo.
- [ ] Banda UHF autorizada en Perú.
- [ ] Tiempo real de colocación y de retiro por prenda, medido en planta.

## 10. Criterio de éxito del piloto

Propuesta **[SUPUESTO]**: menos del 1 % de prendas sin lectura en la estación de armado, 0 prendas con chip detectadas en el control de salida, y 0 prendas con daño visible tras el retiro en la muestra de tejidos delicados.
