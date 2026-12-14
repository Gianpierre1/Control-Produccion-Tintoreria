# Documento técnico: métodos de etiquetado RFID por prenda

> **Estado:** borrador 1 (2026-12-14). Base técnica de la presentación. Complementa `00-propuesta-trazabilidad.md`, `01-opcion-boton-pps.md` y la guía visual `02-guia-visual-etiquetas-rfid.html`.
> **Marcas de evidencia:** **[FUENTE]** publicado por un fabricante o proveedor (no se leyeron fichas completas; la red de la sesión bloqueó varios sitios); **[ESQUEMA]** explicación propia del principio; **[SIN VERIFICAR]** dato recibido o no confirmado; **[JUICIO]** opinión del autor.
> Ninguna cifra de rendimiento, de lavado o de precio está probada en Hialpesa. Todo se decide con muestras.

## 1. Resumen ejecutivo

**Objetivo.** Seguir cada prenda a lo largo de costura, lavandería industrial y estampado, y armar los paquetes de salida contando prendas con un lector, sin conteo manual.

**El sistema (lectores, base de datos, tablets) es el mismo en todos los casos.** Lo que cambia entre métodos es **la etiqueta y cómo se fija a la prenda**. Hay dos modelos de fondo y la elección depende de qué exige el cliente:

| | Modelo A: etiqueta retirable (ciclo cerrado) | Modelo B: etiqueta permanente |
|---|---|---|
| Qué es | Botón PPS reutilizable cosido de forma temporal; se retira en acabados | Etiqueta textil o hilo que queda cosido en la prenda |
| La prenda llega al cliente | Sin chip | Con el chip integrado |
| Método candidato | Botón PPS | Soft Fabric, Soft Knit overlock, Jacquard, E-Thread, LinTRAK, etiqueta de cuidado |
| Número del chip identifica | Al botón (se reutiliza) | A la prenda |

**Pregunta que decide el modelo. [ABIERTO]** ¿Los clientes de Hialpesa exigen prendas sin chip, o aceptan (o piden) una etiqueta suave integrada? Se recibieron ambos planteamientos y hay que cerrarlo con los contratos y los clientes.

**Recomendación. [JUICIO]**
1. Resolver primero el modelo con los clientes.
2. Si no se puede entregar chip: **botón PPS**. Es un producto de la industria de lavandería, y el cosido con botonera aprovecha una máquina que ya existe en la industria. Sus riesgos son operativos (agujeros, pérdidas, retiro) y se prueban en una semana.
3. Si el chip puede quedar: probar **Soft Knit overlock, Soft Fabric y LinTRAK** en paralelo, y mantener **E-Thread** como opción de más riesgo y más discreta.
4. En ambos casos, correr un piloto con muestras de 3 a 4 opciones antes de comprar (§7).

## 2. Requisitos

| Requisito | Detalle | Estado |
|---|---|---|
| Granularidad | Prenda por prenda | Confirmado |
| Procesos que debe soportar | Costura, centrifugado, secado, horno (y lavandería y estampado); algo de químicos | Temperaturas y químicos **[ABIERTO]** |
| Tacto | Imperceptible, sin rigidez (un cliente rechazó una propuesta anterior por una etiqueta rugosa con sustrato de cartón o PET duro) | Confirmado |
| Entrega | Sin chip permanente (modelo A) o con etiqueta suave integrada (modelo B) | **[ABIERTO]** |
| Conteo | Armado de paquetes de salida contando cada prenda al pasarla por el lector | Confirmado |
| Tamaño de paquete | Lo define la orden | Confirmado |
| Retiro | En acabados, antes del empaque (solo modelo A) | Confirmado |
| Máquinas | Máquinas de coser y remalladoras actuales; botonera automática (modelo A) | Por verificar |

## 3. Métodos

### 3.1 Botón RFID PPS reutilizable (Modelo A)

**Qué es.** Un botón de PPS (plástico técnico) con un chip UHF dentro. Se cose con pocas puntadas en una zona oculta o en el margen de costura y se retira en acabados cortando el hilo.

**Cómo se coloca.** Con botonera automática, con 6–8 puntadas de hilo de cadeneta contrastante. **[SIN VERIFICAR]** 3–6 s por prenda y 500–800 prendas/hora (dato recibido, no medido).

**Qué dicen los proveedores. [FUENTE]** Global Tag lista un botón UHF PPS de 18 mm y 2.44 mm de espesor, de dos orificios, montable con máquinas de botones tradicionales. JYL-Tech lista un botón de 18 mm con más de 200 ciclos de lavado industrial y tamaños de 15 a 30 mm; RFIDEcho lista uno de dos orificios con pedido mínimo de 1,000 piezas; JIA RFID ofrece muestra gratuita.

| Ventajas | Desventajas |
|---|---|
| La prenda sale limpia: cumple el requisito de entregar sin chip | Hay que **retirarlo** en cada prenda (2–3 s **[SIN VERIFICAR]**) |
| Se reutiliza: el costo se reparte en muchos usos | Hay que gestionar un **pool**: pérdidas, desgaste, botones que no vuelven |
| Producto conocido en lavandería industrial; resiste agua, químicos y calor (según proveedores) | Las puntadas dejan **agujeros**; se pueden ver en tejidos delicados o claros |
| Mayor tamaño: mejor lectura que una etiqueta fina | Botón rígido: puede **dañar otras prendas** o la máquina, o marcar la tela |
| Se cose con botonera, sin máquinas nuevas **[SIN VERIFICAR]** | La cadeneta puede soltarse si un punto se rompe |
| Retiro y recuperación registrados en el sistema | Una prenda que sale con el botón es un error grave: exige lectura de control en despacho |

**Pruebas clave.** Agujeros tras retirar en los tejidos más delicados; resistencia de la cadeneta al centrifugado; daño del botón a otras prendas y a la máquina; tasa de pérdida del pool; tiempo real de colocación y de retiro.

### 3.2 AD TexTrace Soft Fabric (Modelo B)

**Qué es.** Etiqueta de tela con RFID dentro. **[FUENTE]** Se integra cosiéndola; 10 y 20 mm de ancho, blanco o negro; imprimible con impresoras térmicas estándar.

| Ventajas | Desventajas |
|---|---|
| Se cose como una etiqueta de cuidado normal | **[SIN VERIFICAR]** resistencia a lavandería industrial, vaporizado y calor |
| Aspecto y tacto de etiqueta textil (**[JUICIO]** probablemente suave) | Puede notarse en la zona donde va |
| Imprimible: lleva datos visibles | Una página de Avery sobre Zara indica que esas soluciones no se lavan después de aplicadas **[FUENTE]**: hay que confirmar si aplica |
| Fabricante con presencia en Brasil y México **[FUENTE]** | Largo, alcance y precio sin confirmar |

### 3.3 AD TexTrace Soft Knit overlock (Modelo B)

**Qué es.** Cinta delgada que se inserta en la costura de remalle, entre dos telas. **[FUENTE]** Hay una versión overlock delgada y una «hidden» más ancha, ambas integradas en la costura.

| Ventajas | Desventajas |
|---|---|
| No hay etiqueta visible: queda dentro de la costura | La cinta tiene que pasar por la remalladora **[ESQUEMA]**: se necesita guía o alimentador; sin guía de costura confirmada |
| Máxima suavidad esperada **[JUICIO]** | La aguja pasa cerca de la cinta: hay que medir cuántos chips se dañan |
| Se integra en una costura que ya se hace | Una prenda sin costura de remalle adecuada no la admite |
| | Costura permanente: no se puede retirar |
| | **[SIN VERIFICAR]** el ancho de 6 mm de la cinta y su resistencia a lavandería |

### 3.4 AD TexTrace Jacquard (Modelo B)

**Qué es.** Etiqueta de marca tejida con un inlay RFID en el reverso. **[FUENTE]**

| Ventajas | Desventajas |
|---|---|
| Se cose como la etiqueta de marca que ya llevan las prendas | Solo sirve si la prenda lleva etiqueta de marca; cada cliente pone la suya |
| Buena apariencia y tacto de etiqueta | Depende del proveedor de etiquetas del cliente |
| | Una etiqueta de cuello se puede cortar o retirar |
| | Sin datos de resistencia a lavandería |

### 3.5 Primo1D E-Thread (Modelo B)

**Qué es.** Hilo textil con el chip y dos antenas conductoras dentro. **[FUENTE]** Chip EPC UHF (Impinj M730); se integra durante la producción, oculto bajo la costura de overlock; resiste lavado, estiramiento y temperaturas extremas y no se retira fácilmente (según el fabricante). En 2024 SNCF y Cepovett lo probaron en unos 40,000 uniformes: es un **piloto**.

| Ventajas | Desventajas |
|---|---|
| Lo más discreto: no hay etiqueta | **[SIN VERIFICAR]** cómo se carga en la máquina y cuántos chips por prenda |
| Se siente como un hilo | No encontré precio, disponibilidad ni pedido mínimo |
| Integrado en la costura | Mucho riesgo de integración (hay patentes que señalan que los hilos con funda necesitan máquinas especiales) |
| | Los datos de durabilidad son del fabricante |
| | Costura permanente |

### 3.6 HID LinTRAK (Modelo B)

**Qué es.** Tira textil para ropa de lavandería. **[FUENTE]** HID: modelos de tela con OEKO-TEX Standard 100 nivel 1; EPC Gen2 / ISO 18000-63; unos 200 ciclos de lavado comercial; C10-MRI 10 × 66 mm (se cose en dobladillo o bolsa) con 60 bar de prensa extractora; C15S-MRI-M850 15 × 52 mm; C15SH 15 × 46 mm termosellable; alcance hasta 5 m en C15SH y C15S-MRI-M850.

| Ventajas | Desventajas |
|---|---|
| La mejor documentada para lavandería industrial | **[SIN VERIFICAR]** el tacto: es de lavandería, **[JUICIO]** probablemente más gruesa que una etiqueta de marca |
| Certificación de piel OEKO-TEX nivel 1 (declarada por HID) | Pensada para ropa de cama y uniformes, no para prendas de moda |
| Varias formas de colocar: cosida o termosellada | El termosellado requiere prensa y validar tejidos |
| Fabricante global | Hay que verificar proveedores en Perú y precio |

### 3.7 Etiqueta de cuidado lavable con RFID (HUAYUAN y similares) (Modelo B)

**Qué es.** Cinta blanda con inlay RFID, impresa por fuera. **[FUENTE]** Listados de fabricantes chinos: 50–70 × 15–30 mm, imprimible y programable. No se encontró información específica de HUAYUAN.

| Ventajas | Desventajas |
|---|---|
| Se cose como una etiqueta de cuidado | Calidad y ensayos muy variables entre fabricantes |
| Cinta blanda | Una guía técnica advierte que muchas etiquetas «200 ciclos» se probaron con lavado doméstico (ISO 6330, 60 °C), no industrial **[FUENTE]** |
| Precio probablemente bajo **[JUICIO]** | Riesgo de falta de garantía y de soporte |
| Imprimible | Hay que exigir norma y temperatura del ensayo |

### 3.8 Descartado en esta etapa: parche termosellable genérico

Hay productos y patentes de parches RFID planos que se aplican con calor (por ejemplo, AD TexTrace Heat Seal LoG, un inlay de 0.35 mm con recubrimiento planchable de un expositor). **[FUENTE]** No se profundizó: no se cose, necesita prensa, y al retirarla suele destruirse. Puede volver como alternativa si ninguna otra opción cumple.

## 4. Matriz comparativa

Las notas de suavidad y de integración son **[JUICIO]** y deben confirmarse con muestras.

| Método | Modelo | Suavidad | Lavandería industrial | Integración | Retiro | Madurez |
|---|---|---|---|---|---|---|
| Botón PPS | A | Rígido, pero se retira | Alta (según proveedores, a probar) | Botonera | Sí (acabados) | Alta en lavandería |
| Soft Fabric | B | Alta | Sin dato | Costura de etiqueta | No | Producto comercial |
| Soft Knit overlock | B | Muy alta | Sin dato | Media: hay que pasar la cinta por el overlock | No | Producto comercial |
| Jacquard | B | Alta | Sin dato | Solo si hay etiqueta de marca | No | Producto comercial |
| E-Thread | B | Muy alta | El fabricante dice alta | Incierta | No | Piloto |
| LinTRAK | B | A probar | Alta (HID) | Alta (cosida) o media (termosellada) | No | Producto comercial |
| Care label genérica | B | Media a alta | Depende | Alta | No | Muy variable |

## 5. Impacto en el sistema

| Aspecto | Modelo A (botón) | Modelo B (permanente) |
|---|---|---|
| Identidad | `tag` + `asignacion_tag` (inicio y fin) + `prenda` | EPC = prenda |
| Pool de etiquetas | Sí: cálculo, pérdidas, desgaste | No |
| Estación de retiro | Sí, en acabados | No |
| Control de salida | Lector que detecta chips que salen | Lector que verifica que sí llevan chip |
| Armado de paquetes | Igual: una prenda por vez, antena apantallada | Igual |
| Lectores | Botonera (vínculo), armado, entrada y salida de lavandería y estampado, retiro, despacho | Igual, sin retiro |

## 6. Proveedores

> **No se pudo confirmar ningún distribuidor ni integrador en Perú.** Zebra e Impinj tienen localizadores de socios por país: ahí se identifican los integradores locales. Los precios, pedidos mínimos y plazos no se encontraron y se deben cotizar.

**Etiquetas**

| Proveedor | Producto | Qué se encontró | Fuente |
|---|---|---|---|
| Avery Dennison | AD TexTrace (Soft Fabric, Soft Knit, Jacquard) | Fábricas de RFID en Brasil y México para Latinoamérica; sin confirmar distribuidor en Perú | [Avery Dennison](https://apparelsolutions.averydennison.com/en/products/ad-textrace) · [Brasil](https://www.rfidjournal.com/news/avery-dennison-opens-rfid-factory-in-brazil/194446/) |
| HID Global | LinTRAK (C10-MRI, C15S-MRI-M850, C15SH) | OEKO-TEX nivel 1; 200 ciclos comerciales | [HID](https://www.hidglobal.com/solutions/textile-rfid-tags) |
| Primo1D | E-Thread | Hilo con chip Impinj M730; piloto SNCF; sin precio ni datos de compra | [Impinj](https://impinj.com/library/blog/how-primo1d-threads-a-path-to-textile-recycling-with-rain-rfid) · [RFID Journal](https://www.rfidjournal.com/?p=222182) |
| Global Tag (WIOT) | Botón UHF PPS 18 mm, 2 orificios | Montable con máquinas de botones | [Ficha](https://wiot-group.com/storage/4327/Laundry-Family-Tag-Datasheet.pdf) |
| JYL-Tech | Botón PPS 15–30 mm | >200 ciclos industriales (proveedor) | [Made-in-China](https://jyltech.en.made-in-china.com/product/fmtUxrsEDYcz/China-Dia18mm-High-Temperature-Resistant-Waterproof-Washable-UHF-RFID-Laundry-Tag.html) |
| RFIDEcho | Botón PPS 2 orificios, UHF/HF | Pedido mínimo 1,000 | [Producto](https://rfidecho-site1.pages.dev/rfid-tags/pps-rfid-laundry-button-tag-2-hole/) |
| JIA RFID | Botón PPS y etiquetas de lavandería | Muestra gratuita a solicitud | [PPS](https://jiarfidtag.com/pps-round-rfid-button-laundry-tag-for-clothing) |
| Leghorn Group | Botón de lavandería LGBL | Pocos datos | [Producto](https://www.leghorngroup.com/rfid-button-laundry-tag-lgbl/) |
| GAOTek | Etiquetas de lavandería | Pocos datos | [GAOTek](https://gaotek.com/?p=200791) |

**Lectores y estación de armado**

| Proveedor | Producto | Qué se encontró | Fuente |
|---|---|---|---|
| Impinj | Lector R700 | Linux, API REST y MQTT, IP65. Probado en un túnel con alta densidad por Clustag (100 % de exactitud en 90 de 100 pruebas con cajas metálicas, datos del fabricante) | [Clustag e Impinj](https://www.supplychaindive.com/press-release/20260624-clustag-and-impinj-automate-item-level-shipment-verification-with-near-perf/) |
| Zebra | Lector fijo FX9600 | 8 puertos de antena, PoE, IP53; la versión para EE. UU. es 902–928 MHz | [Zebra](https://www.zebra.com/gb/en/products/spec-sheets/rfid/rfid-readers/fx9600.html) |
| Zebra (Latinoamérica) | Portafolio RFID, etiquetas y lectores | Página en español | [Zebra LA](https://www.zebra.com/la/es/products/rfid.html) |
| ZKTeco | Lector UHF (anuncio en MercadoLibre Perú) | Alternativa económica; sin verificar al vendedor ni la garantía | [MercadoLibre](https://www.mercadolibre.com.pe/uhf10-pro-zk-teco/up/MPEU2459519977) |

**Frecuencia.** Las versiones de lector se venden por región (la versión de EE. UU. del FX9600 cubre 902–928 MHz). La banda UHF permitida en Perú se debe confirmar con el MTC antes de comprar, y se debe pedir la versión correcta.

## 7. Plan de pruebas

**Etapa 0: selección de muestras (3–6 semanas).** Pedir muestras de 3–4 métodos. Los proveedores de botones PPS ofrecen muestras. Para cada una:

| Prueba | Qué se mide | Criterio **[SUPUESTO]** |
|---|---|---|
| Tacto | Evaluación a ciegas por producción y por calidad (y, si es posible, por un cliente) | Sin rechazo |
| Cosido | Tiempo de colocación y tasa de chips dañados por la aguja | Sin pérdida de chips relevante |
| Lectura cosida | Tasa de lectura en la antena apantallada, en 100 prendas × varias repeticiones | ≥ 99 % |
| Proceso | Lectura después de centrifugado, secado, horno y lavandería, con el ciclo real | 100 % de lectura tras el ciclo |
| Daño a la prenda | Marcas, agujeros y daño a otras prendas | Sin defectos visibles |
| Retiro (solo botón) | Tiempo, daño de la tela y pérdidas del pool | Sin daño |

Etapa 1: línea base de tiempo de conteo y de búsqueda. Etapa 2: un puesto de armado en paralelo al conteo manual. Etapa 3: una línea. Etapa 4: costura completa. Detalle en `00-propuesta-trazabilidad.md`.

## 8. Costos a cotizar

Sin cifras. Rubros: etiquetas o botones (costo unitario y pedido mínimo), botonera y accesorios (modelo A), lectores y antenas apantalladas, impresora de tickets, tablets, servidor, desarrollo, instalación y pruebas. Para el botón: el tamaño del pool = producción diaria × días entre etiquetado y retiro + reserva (ver `01-opcion-boton-pps.md`).

## 9. Riesgos principales

| Riesgo | Mitigación |
|---|---|
| El cliente exige otro modelo (con o sin chip) | Cerrar el modelo antes de comprar |
| Etiqueta que no resiste el ciclo real | Ensayo con el ciclo de la planta antes de comprar |
| Se siente la etiqueta | Prueba a ciegas con muestras |
| Daño a la aguja o a la tela | Medir tasa de daño y agujeros en la etapa 0 |
| Lectura insuficiente en el armado | Medirla en el piloto; antena apantallada |
| Prenda con botón que sale al cliente (modelo A) | Estación de retiro y control en despacho |
| Proveedor sin soporte en Perú | Integrador local y muestras antes de la compra |
| Frecuencia no autorizada | Confirmar con el MTC |

## 10. Decisiones y preguntas abiertas

- [ ] ¿Modelo A (sin chip al cliente) o modelo B (etiqueta permanente)?
- [ ] Temperaturas y tiempos reales de secado, horno y centrifugado; químicos, pH y vaporizado.
- [ ] Tejidos más delicados para la prueba de agujeros y marcas.
- [ ] ¿La botonera admite un lector al lado? (modelo A)
- [ ] Producción diaria y días de ciclo (tamaño del pool).
- [ ] ¿Qué clientes ponen su propia etiqueta de marca? (Jacquard)
- [ ] Banda UHF autorizada en Perú.
- [ ] Integrador o distribuidor local de lectores y etiquetas.
- [ ] Precios, pedidos mínimos y plazos de cada proveedor.

## 11. Fuentes

- [AD TexTrace, Avery Dennison](https://apparelsolutions.averydennison.com/en/products/ad-textrace)
- [Ficha Soft Fabric](https://rfid-test.averydennison.com/content/dam/rfid/en/products/textrace/info-sheets/AD-TexTrace-Soft-Fabric-Product-Information-Sheet.pdf), [Soft Knit](https://rfid.averydennison.com/content/dam/rfid/en/products/textrace/info-sheets/AD-TexTrace-Soft-Knit-Product-Information-Sheet.pdf) y [Jacquard](https://rfid.averydennison.com/content/dam/rfid/en/products/textrace/info-sheets/AD-TexTrace-Jacquard-Fabric-Product-Information-Sheet.pdf) (los datos vienen de los resultados de búsqueda; las fichas no se pudieron abrir)
- [HID, etiquetas textiles](https://www.hidglobal.com/solutions/textile-rfid-tags) y [LinTRAK C15SH](https://www.hidglobal.com/products/lintrak-c15sh-m730-uhf-tag)
- [Impinj sobre Primo1D](https://impinj.com/library/blog/how-primo1d-threads-a-path-to-textile-recycling-with-rain-rfid) y [RFID Journal, piloto SNCF](https://www.rfidjournal.com/?p=222182)
- [Syntek: etiquetas de cuidado RFID](https://www.syntekrfid.com/info/heat-transfer-rfid-care-labels-what-500-wash-103517143.html)
- [RFID Journal, Crystal Group](https://www.rfidjournal.com/news/crystal-group-uses-rfid-tags-to-track-garment-production/81280/) y [fábrica china](https://rfidjournal.com/?p=83717)
- [Patente US 11443160, ubicación de etiquetas](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11443160)
- Proveedores de botón PPS, lectores y mercado local: ver §6.
