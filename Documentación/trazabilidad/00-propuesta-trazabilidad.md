# Propuesta: trazabilidad por prenda con RFID

> **Estado:** borrador 3 (2026-12-14). Reemplaza el borrador 1, que proponía escaneo por QR (nivel 1). Incorpora las respuestas de planta: procesos, paquete variable, retiro de etiqueta y operación común de etiquetado. Lo marcado como **[SUPUESTO]** no fue confirmado y debe validarse. Lo marcado como **[ABIERTO]** está sin decidir. Lo marcado como **[VERIFICAR]** viene de proveedores o patentes y debe probarse con muestras propias.
> **Alcance de la visión:** corte, costura, lavandería (en parte), acabados y estampados. **Fase 1: costura.**
> Parte del sistema de tablets y tickets descrito en `../costura/03-app-tablet.md`.

## 1. Problema y objetivo

**Problema.** Hoy no se sabe con certeza en qué etapa ni en qué puesto está cada prenda. Los paquetes se cuentan a mano, lo que da errores de conteo, búsquedas manuales y esperas entre procesos que nadie ve. **[SUPUESTO]** *Las cifras concretas no se han medido: se miden en la línea base.*

**Objetivo.** Saber **qué prenda está dónde y por dónde pasó**, con hora de cada movimiento, y **armar los paquetes de salida contando automáticamente cada prenda**, sin que una persona cuente.

**Decisión de diseño.** El control es **por prenda**, con una etiqueta RFID UHF individual que sobrevive a costura, **centrifugado, secado y horno** (y a lo demás que se confirme de lavandería, acabados y estampados), y que **se retira antes de enviar la prenda al cliente**. Un intento anterior fracasó por usar una etiqueta de cartón demasiado tosca al coserla. Esta propuesta cambia el tipo de etiqueta y el momento en que se coloca.

## 2. Alcance

| Fase | Áreas | Qué se hace |
|---|---|---|
| **1** | **Costura** | Etiquetado de cada prenda al inicio de la primera operación, lectura en entrada y salida de la línea, estación de armado de paquetes con conteo automático, tablero |
| 2 | Corte | Vincular el paquete de piezas con las prendas que nacerán de él; generación de tickets |
| 3 | Lavandería, acabados y estampados | Lectores en la entrada y salida de cada área; la etiqueta debe resistir agua, calor y químicos |
| 4 | Despacho y cliente | Estado de la orden y consulta externa **[ABIERTO]** |

## 3. Flujo completo de la fase 1

1. **Corte.** Se arman paquetes de **piezas** y cada paquete lleva un ticket con QR (ya diseñado). Un paquete va a **una sola línea** de costura.
2. **Operación de etiquetado (común a todos los estilos).** Como la primera operación varía por estilo, se crea una **operación propia de etiquetado RFID**, igual para todos y puesta al inicio de la ruta. Tiene su tiempo asignado en la tabla de tarifas, así que entra en la eficiencia como cualquier otra operación. En ella se coloca la etiqueta (ver §5).
3. **Vínculo prenda ↔ paquete.** Al etiquetar, el sistema lee el EPC de la etiqueta y lo liga al ticket del paquete, con orden, color y talla. Así cada prenda queda identificada desde el primer minuto de costura.
4. **Seguimiento dentro de costura.** Lectores en la entrada y salida de cada línea registran el movimiento. Las tablets siguen registrando operaciones, pausas y eficiencia (ya diseñado).
5. **Salida de costura: estación de armado de paquetes.** Cada prenda pasa una por una por un lector. El sistema cuenta, valida y, al llegar al tamaño del paquete, cierra el paquete e imprime su ticket. El tamaño es **variable**: se toma de la orden (o lo indica quien arma), y se ve en pantalla. **Nadie cuenta a mano.** Ver §4.
6. **Siguiente proceso.** El paquete armado viaja con su ticket; su contenido queda registrado por EPC.
7. **Retiro de la etiqueta (antes del cliente).** En una estación de retiro se lee cada etiqueta, se registra como retirada y se verifica que **ninguna prenda salga con chip** (ver §5.3).

## 4. Estación de armado de paquetes

| Elemento | Detalle |
|---|---|
| Lectura | Una prenda a la vez, por una **antena apantallada** de corto alcance (túnel o caja de lectura) para no leer prendas vecinas |
| Validación | Cada lectura se compara con la orden (orden, color, talla). Si no corresponde: alerta y no se cuenta |
| Duplicados | La misma etiqueta no se cuenta dos veces |
| Prenda sin chip o con chip dañado | Se desvía a una mesa de reetiquetado; queda registrada la sustitución |
| Cierre | El tamaño del paquete es variable. La pantalla muestra el objetivo (de la orden) y el contador. Al llegar, se cierra solo; si quien arma cierra antes o después, debe confirmar y queda registrada la diferencia. Se imprime el ticket y se liga la lista de EPCs |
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

### 5.1b Condiciones del proceso (respuesta de planta)

Las prendas pasan por **centrifugado, secado y horno**. Eso implica:

- **Esfuerzo mecánico del centrifugado:** la etiqueta debe estar firmemente fijada y no puede tener bordes rígidos que se claven o se rompan.
- **Calor del secado y del horno:** se necesitan las temperaturas y tiempos reales. **[ABIERTO]** Como referencia, vi en hojas de proveedor etiquetas de lavandería selladas a 200 °C por 15 s y soportando túnel de acabado a 170–185 °C por 10–30 min (HID MuTRAK M730, PosiTag). **[VERIFICAR]** Si el horno supera esos valores, hay que buscar otro material.
- **Agua y químicos:** si las prendas también pasan por baños o tintura, hay que añadir pH, productos y temperaturas.

### 5.2 Criterios de aceptación de la muestra

1. **Sensación y aspecto:** no se nota por dentro ni se siente (revisión por producción y por el cliente).
2. **Colocación:** se coloca en el tiempo de operación asignado, sin máquina especial.
3. **Supervivencia:** tasa de lectura tras centrifugado, secado, horno y los demás procesos reales de la planta. Sin cifra mínima definida **[ABIERTO]**; se propone 100 % de lectura tras el ciclo completo en una muestra de 100 prendas.
4. **Lectura:** tasa de lectura en la estación de armado, repetida en varios turnos.
5. **Retiro:** se puede quitar sin dañar ni marcar la prenda y sin dejar rastro visible para el cliente.
6. **Costo por prenda:** definido por las cotizaciones. Se acepta que no sea reutilizable.

> Los datos de durabilidad que figuran en la literatura son de proveedores y patentes. No se aceptan hasta probarlos con las telas, los lavados y los acabados de la planta.

### 5.3 Retiro antes del cliente

Que la etiqueta se retire cambia lo que conviene probar: una etiqueta cosida en la etiqueta de cuidado o termosellada y difícil de quitar **no sirve**. Hay que preferir una que se coloque en un **lugar y de una forma que permita cortarla o despegarla limpiamente** (por ejemplo una pestaña cosida en el margen de la costura, o una etiqueta fijada con una puntada fácil de cortar). **[VERIFICAR]** con muestras.

Estación de retiro:

1. La persona retira la etiqueta y la pasa por un lector antes de desecharla: el sistema registra la prenda como **"etiqueta retirada"**.
2. Al despacho se agrega una **lectura de control en la salida**: si un portal o lector detecta un chip en una prenda que va al cliente, da alerta.
3. Las etiquetas retiradas se desechan o, si el modelo lo permite, se recuperan para reutilizar. La propuesta no depende de la reutilización.

## 6. Lectores y puntos de lectura

| Punto | Equipo | Qué registra |
|---|---|---|
| Etiquetado (primera operación) | Lector de mesa o portátil + tablet | Vínculo EPC ↔ ticket |
| Entrada y salida de línea | Lector fijo con antena en la puerta o en la mesa | Movimiento de las prendas entre áreas |
| Estación de armado | Antena apantallada + PC o tablet + impresora | Conteo y cierre de paquetes |
| Reetiquetado | Lector de mesa | Sustitución de etiquetas |
| Retiro de etiqueta y control de salida | Lector de mesa + lector en la salida | Etiqueta retirada y ausencia de chips en lo que va al cliente |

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
| La etiqueta no sobrevive a centrifugado, secado, horno u otros procesos | Pruebas de supervivencia con el ciclo real antes de comprar |
| Una prenda sale al cliente con la etiqueta puesta | Estación de retiro con lectura obligatoria y lector de control en la salida |
| El retiro marca o daña la prenda | Probar el método de retiro en la etapa 0 como criterio de aceptación |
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
- [ ] **Temperaturas y tiempos reales** de secado y horno, y qué químicos o tinturas intervienen.
- [ ] ¿En qué punto de la ruta va la operación de etiquetado, y a qué área se asigna (¿se hace antes de la primera operación de cada estilo?)
- [ ] ¿Quién arma los paquetes de tamaño variable y de dónde se toma el tamaño: orden, planeamiento o criterio?
- [ ] ¿Hay punto de control de calidad en costura?
- [ ] ¿Quién consulta el tablero: supervisor de línea, jefe de planta, planeamiento?
- [ ] ¿Dónde se hace el retiro de la etiqueta (en acabados, antes del empaque)?
- [ ] Tablas de SQL Server (ver el documento de información pendiente de costura).
- [ ] Formato final de la propuesta (documento o presentación) y destinatarios.
