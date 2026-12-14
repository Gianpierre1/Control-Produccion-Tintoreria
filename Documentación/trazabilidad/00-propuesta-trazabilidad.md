# Propuesta: trazabilidad por prenda con RFID

> **Estado:** borrador 2 (2026-12-14). Reemplaza el borrador 1, que proponía escaneo por QR (nivel 1). Lo marcado como **[SUPUESTO]** no fue confirmado y debe validarse. Lo marcado como **[ABIERTO]** está sin decidir. Lo marcado como **[VERIFICAR]** viene de proveedores o patentes y debe probarse con muestras propias.
> **Alcance de la visión:** corte, costura, lavandería (en parte), acabados y estampados. **Fase 1: costura.**
> Parte del sistema de tablets y tickets descrito en `../costura/03-app-tablet.md`.

## 1. Problema y objetivo

**Problema.** Hoy no se sabe con certeza en qué etapa ni en qué puesto está cada prenda. Los paquetes se cuentan a mano, lo que da errores de conteo, búsquedas manuales y esperas entre procesos que nadie ve. **[SUPUESTO]** *Las cifras concretas no se han medido: se miden en la línea base.*

**Objetivo.** Saber **qué prenda está dónde y por dónde pasó**, con hora de cada movimiento, y **armar los paquetes de salida contando automáticamente cada prenda**, sin que una persona cuente.

**Decisión de diseño.** El control es **por prenda**, con una etiqueta RFID UHF individual que sobrevive a costura, lavandería, acabados y estampados. Un intento anterior fracasó por usar una etiqueta de cartón demasiado tosca al coserla. Esta propuesta cambia el tipo de etiqueta y el momento en que se coloca.

## 2. Alcance

| Fase | Áreas | Qué se hace |
|---|---|---|
| **1** | **Costura** | Etiquetado de cada prenda al inicio de la primera operación, lectura en entrada y salida de la línea, estación de armado de paquetes con conteo automático, tablero |
| 2 | Corte | Vincular el paquete de piezas con las prendas que nacerán de él; generación de tickets |
| 3 | Lavandería, acabados y estampados | Lectores en la entrada y salida de cada área; la etiqueta debe resistir agua, calor y químicos |
| 4 | Despacho y cliente | Estado de la orden y consulta externa **[ABIERTO]** |

## 3. Flujo completo de la fase 1

1. **Corte.** Se arman paquetes de **piezas** y cada paquete lleva un ticket con QR (ya diseñado). Un paquete va a **una sola línea** de costura.
2. **Inicio de la primera operación.** La operaria **coloca la etiqueta RFID** en cada prenda del paquete, como parte de esa operación. La etiqueta se cose en la costura o en la etiqueta de cuidado, o se sella con calor (ver §5).
3. **Vínculo prenda ↔ paquete.** Al etiquetar, el sistema lee el EPC de la etiqueta y lo liga al ticket del paquete, con orden, color y talla. Así cada prenda queda identificada desde el primer minuto de costura.
4. **Seguimiento dentro de costura.** Lectores en la entrada y salida de cada línea registran el movimiento. Las tablets siguen registrando operaciones, pausas y eficiencia (ya diseñado).
5. **Salida de costura: estación de armado de paquetes.** Cada prenda pasa una por una por un lector. El sistema cuenta, valida y, al llegar al tamaño del paquete, cierra el paquete e imprime su ticket. **Nadie cuenta a mano.** Ver §4.
6. **Siguiente proceso.** El paquete armado viaja con su ticket; su contenido queda registrado por EPC.

## 4. Estación de armado de paquetes

| Elemento | Detalle |
|---|---|
| Lectura | Una prenda a la vez, por una **antena apantallada** de corto alcance (túnel o caja de lectura) para no leer prendas vecinas |
| Validación | Cada lectura se compara con la orden (orden, color, talla). Si no corresponde: alerta y no se cuenta |
| Duplicados | La misma etiqueta no se cuenta dos veces |
| Prenda sin chip o con chip dañado | Se desvía a una mesa de reetiquetado; queda registrada la sustitución |
| Cierre | Al llegar al número de prendas del paquete, se imprime el ticket y se liga la lista de EPCs |
| Pantalla | Contador por orden, color y talla, y alertas visibles para quien arma |
| Verificación opcional | Una lectura global del paquete cerrado con un portal o túnel para confirmar el conteo. **[VERIFICAR]** su exactitud con prendas apiladas |

## 5. La etiqueta: el requisito difícil

La etiqueta debe ser **blanda, fina, que se pueda coser o sellar, que no se note** y que **sobreviva a lavandería, acabados y estampados**. Es un compromiso real: las etiquetas más resistentes suelen ser rígidas y las más blandas suelen resistir menos.

### 5.1 Opciones a probar

| Opción | Cómo se coloca | Ventajas | Riesgos |
|---|---|---|---|
| **Etiqueta tejida o de tela con inlay RFID** (por ejemplo AD TexTrace) | Se cose como etiqueta de cuidado | No se nota; se integra al proceso | Rendimiento reducido en etiquetas pequeñas; la aguja puede dañar el chip si se cose encima |
| **Parche termosellable** (inlay fino o transfer) | Se aplica con prensa en el interior de la prenda | Plano, flexible, sin costura | Temperatura de aplicación; tiene que resistir el planchado y los procesos de calor |
| **Etiqueta de tela con antena textil** | Se cose sobre una costura | Muy discreta | Mucho de esto es patente; **[VERIFICAR]** que exista como producto |
| **Etiqueta de lavandería (PPS o silicona)** | Se cose en el dobladillo o en una bolsa | Resiste agua y calor industrial **[VERIFICAR]** | Más gruesa; es la que más riesgo tiene de notarse |

### 5.2 Criterios de aceptación de la muestra

1. **Sensación y aspecto:** no se nota por dentro ni se siente (revisión por producción y por el cliente).
2. **Colocación:** se coloca en el tiempo de operación asignado, sin máquina especial.
3. **Supervivencia:** tasa de lectura tras el lavado y los procesos reales de la planta. Sin cifra mínima definida **[ABIERTO]**; se propone 100 % de lectura tras el ciclo completo en una muestra de 100 prendas.
4. **Lectura:** tasa de lectura en la estación de armado, repetida en varios turnos.
5. **Costo por prenda:** definido por las cotizaciones. Se acepta que no sea reutilizable.

> Los datos de durabilidad que figuran en la literatura son de proveedores y patentes. No se aceptan hasta probarlos con las telas, los lavados y los acabados de la planta.

## 6. Lectores y puntos de lectura

| Punto | Equipo | Qué registra |
|---|---|---|
| Etiquetado (primera operación) | Lector de mesa o portátil + tablet | Vínculo EPC ↔ ticket |
| Entrada y salida de línea | Lector fijo con antena en la puerta o en la mesa | Movimiento de las prendas entre áreas |
| Estación de armado | Antena apantallada + PC o tablet + impresora | Conteo y cierre de paquetes |
| Reetiquetado | Lector de mesa | Sustitución de etiquetas |

**[VERIFICAR]** Modelos y cantidades, tras definir la etiqueta. La frecuencia debe ser **UHF EPC Gen2** y cumplir la regulación peruana vigente. Hay que confirmar la banda autorizada.

## 7. Integración

- **ERP (SQL Server):** lectura de órdenes, estilos, rutas de operaciones y tiempos. Sincronización periódica del servidor, sin que las tablets ni los lectores toquen el ERP. Faltan los nombres de las tablas (ver `../costura/04-informacion-pendiente.md`).
- **Servidor local:** API, base de datos y tableros dentro de la red de la planta, sin nube.
- **Tablets y lectores:** envían eventos al servidor con identificador único (idempotentes y con modo sin conexión), como ya está diseñado.
- **Modelo de datos nuevo:** `prenda` (EPC, orden, color, talla, paquete de origen, paquete de salida), `lectura` (EPC, lector, hora) y `paquete_salida`.

## 8. Piloto y despliegue

| Etapa | Duración orientativa | Qué se hace | Criterio para pasar |
|---|---|---|---|
| 0. Selección de etiqueta | 3–6 semanas | Pedir muestras de 3 a 4 opciones; probar colocación, aspecto, lavado y procesos reales | Una opción cumple los criterios de §5.2 |
| 1. Línea base | 1–2 semanas | Medir cuánto cuesta hoy armar y contar paquetes y cuánto cuesta buscar una prenda o un paquete | Cifras registradas |
| 2. Un puesto de armado | 2–3 semanas | Estación de armado con una orden real, en paralelo al conteo manual | El conteo del sistema coincide con el manual en todas las tandas |
| 3. Una línea completa | 3–4 semanas | Etiquetado, lectura en línea y tablero | Menos del 1 % de prendas sin lectura **[SUPUESTO: meta]** |
| 4. Costura completa | 1–2 meses | Todas las líneas | Estabilidad y adopción |

## 9. Beneficios esperados

Sin cifras confirmadas, se expresan como lo que se medirá en la línea base:

- Conteo sin errores y sin tiempo humano dedicado a contar.
- Menos tiempo buscando prendas y paquetes.
- Detección inmediata de prendas faltantes, sobrantes o de otra orden.
- Historial por prenda para reclamos y reproceso.
- Datos para medir esperas entre procesos y para balancear líneas.

## 10. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| La etiqueta se nota o molesta al cliente | Selección de etiqueta por pruebas (§5); validación con el cliente antes del piloto |
| La etiqueta no sobrevive a lavandería, acabados o estampados | Pruebas de supervivencia con el ciclo real antes de comprar |
| Aguja o prensa dañan el chip | Colocar la etiqueta lejos de la línea de aguja o validar la presión y temperatura; medir tasa de chips muertos tras colocar |
| Lectura fallida en la estación de armado | Antena apantallada, una prenda por vez; reetiquetado de prendas sin lectura; medir la tasa en el piloto |
| Prendas húmedas o con metal (botones, cierres) afectan la lectura | Probar con los estilos más difíciles primero |
| Costo por prenda | Cotizar volumen real; evaluar etiqueta única para todo el proceso en lugar de varias |
| Resistencia del personal | Que la colocación forme parte de la operación; que la costurera vea sus propios datos |
| Regulación de frecuencia | Confirmar la banda UHF autorizada en Perú antes de comprar lectores |
| Sin acceso a las tablas del ERP | Es el primer bloqueo hoy; ver preguntas abiertas |

## 11. Costos

No se incluyen cifras. Los rubros a cotizar en Perú son: etiquetas RFID (costo por prenda y mínimo de compra), lectores fijos y de mesa, antenas apantalladas, impresora de tickets e insumos, tablets, servidor, desarrollo de la app y del servidor, e instalación. El costo por prenda es el rubro que más pesa con volumen, y se decide en la etapa 0.

## 12. Preguntas abiertas

- [ ] ¿Qué etiquetas se muestrean y quién consigue las muestras (proveedor local o importación)?
- [ ] ¿Qué procesos exactos de lavandería, acabados y estampados debe resistir (temperaturas, ciclos, químicos)?
- [ ] ¿La primera operación de cada línea es la misma para todos los estilos, o varía?
- [ ] ¿Cuántas prendas lleva un paquete de salida y es fijo o variable?
- [ ] ¿Hay punto de control de calidad en costura?
- [ ] ¿Quién consulta el tablero: supervisor de línea, jefe de planta, planeamiento?
- [ ] ¿La etiqueta puede ir a cliente o debe retirarse antes del despacho?
- [ ] Tablas de SQL Server (ver el documento de información pendiente de costura).
- [ ] Formato final de la propuesta (documento o presentación) y destinatarios.
