# Blood & Sand App (desarrollo a medida para gimnasios) · Business plan

**Verdict: Not yet**

- ✓ Each implementación (gimnasio) earns $1020000.00 before fixed costs (57% contribution).
- ✓ Year 1 operating profit: $5,280,000.
- ✗ 0 of 20 simulated buyers buy (0%, the bar is 25%).

| key number | |
| --- | ---: |
| Price | $1800000.00 a implementación (gimnasio) |
| Profit margin at plan | 48% per implementación (gimnasio) |
| Break-even | 1 implementación (gimnasio)s a day |
| Year 1 operating profit | $5,280,000 |
| Startup spend | $375,000 |
| Cash needed before it pays for itself | $375,000 |
| Startup money earned back | month 1 |
| Buyer panel | 0 buy · 20 pass |

## The idea

- What it is: un desarrollador freelance en Santiago de Chile cobra por construir y entregar una app web propia (PWA) de reservas y pagos para un gimnasio. El primer proyecto (para el gimnasio Blood & Sand) ya está construido: front Angular 21 (~6.700 líneas, 17 pantallas, PWA instalable, push), API en Go (~6.000 líneas, 11 módulos, Docker), integraciones Webpay (Transbank) y Mercado Pago, roles invitado/alumno/coach/admin, panel admin (ventas, ocupación, usuarios, horario, pagos/reembolsos, catálogo, avisos push).
- Who it is for: dueños de gimnasios, boxes y estudios de combate/fuerza/funcional en Santiago con 80 a 600 alumnos activos. Primero el cliente Blood & Sand; después, revender/adaptar el mismo producto a otros gimnasios.
- What it sells, at what price: precio de prueba $4.500.000 + IVA pago único o 12 cuotas de $420.000 + IVA; mantención+hosting opcional desde $90.000 + IVA/mes tras 3 meses de garantía. El precio está por decidir: esta es la pregunta.
- Where and how: venta directa (contacto personal, Instagram, recomendación entre dueños de gimnasios); entrega en ~6 semanas; hosting en VPS con Docker.
- Budget and constraints: lo hace una persona que trabaja con empleo de tiempo completo; desarrollo asistido por IA (el primer proyecto se hizo en pocos días calendario). Sin presupuesto de marketing. Competencia SaaS: Boxmagic (desde $39.900 + IVA/mes, contrato mínimo 6 meses), AgendaPro ($34.900–$249.900 + IVA/mes, pago online 2,99% + $100). Tarifas de desarrollo en Chile: 2x3.cl cita $64.000/hora-hombre en agencia; lemon.io mediana senior ~USD 35/h; MVP SaaS con integraciones USD 8.000–20.000 (villelabs).

## Summary

Blood & Sand App es una app web propia (PWA + API) de reservas y pagos para gimnasios, ya construida y funcionando para Blood & Sand en Santiago. Se cobra como producto reutilizable: implementación + plan de cuidado mensual.

**Veredicto: Not yet.** Cada implementación deja $1.020.000 (57%) y el año 1 da $5,28M de utilidad con 7 gimnasios, pero 0 de 20 compradores simulados compraron en las dos versiones de la oferta.

- El directorio (3 × "fund if", 3,7/10) y el panel coinciden: el freno es la confianza (sin referencias, "¿quién responde si Webpay falla?") y que el cuidado mensual se sienta como otro arriendo.
- Discrepan en el precio: el panel ancla a lo que ve (rango $0,8–3,0M con la oferta de $4,5M; $0,6–2,0M con la de $2,4M). $1,8M es el único punto dentro de ambos.
- Riesgo mayor: soporte de una sola persona con jornada completa. Respuesta: runbook + documentación + monitoreo de pagos, y cupos limitados (3 fundadores).
- Para empezar se necesitan ~$375.000 (demo + documentación).

**Esta semana:** cerrar Blood & Sand a $1,8M + IVA (12 × $150.000 con cuidado incluido) y pedirle al dueño que sea referencia a cambio de esas condiciones.

## What the board said

**Voto: 3 × FUND IF (financiar con condiciones). Puntaje promedio 3,7/10** (Ofertas 4, Monopolio 3, Producto 4).

### Riesgos que levantó más de un miembro
1. **Confianza y soporte**: nadie responde "¿qué pasa si Webpay falla un viernes en la noche?" ni "¿quién lo mantiene si el desarrollador se va?" (los tres).
2. **Se compara contra un precio SaaS**: $4,5M equivalen a 7-8 años de Boxmagic; la mantención de $90.000 supera lo que pagan hoy (Ofertas, Monopolio).
3. **Es un proyecto a medida, no un producto**: fácil de copiar, sin efecto red ni marca; hay que venderlo como producto estándar (Monopolio, Producto).

### Condiciones (checklist)
- [ ] Caso Blood & Sand documentado con cifras reales (reservas online, pagos, horas de admin ahorradas) y el dueño dispuesto a recomendarlo.
- [ ] Soporte por escrito: tiempos de respuesta, monitoreo de pagos, plan B si el desarrollador no está (documentación + runbook).
- [ ] Precio dentro del rango del panel (bajo ~$2,8-3,0M) o entrada baja + mensualidad parecida a Boxmagic.
- [ ] Un producto estándar con una promesa de una frase; cortar lo que no la sirva.
- [ ] Revisar lo que no se ve (pruebas de pagos y reembolsos, backups, seguridad) antes de vender a un segundo gimnasio.
- [ ] Volver a testear la oferta con el panel antes de vender en frío.

### La versión más fuerte que ve el directorio
No vender "desarrollo a medida de $4,5M", sino un **producto propio para gimnasios con implementación de ~$1,5-3M y un plan de cuidado mensual parecido a Boxmagic**, con Blood & Sand como cliente fundador y caso de referencia, apuntando primero a gimnasios que piensan abrir otra sede (no pagan por alumno). Es distinto a lo propuesto: el negocio está en la base reutilizable más la mensualidad, no en el cobro único.

Desacuerdo: Monopolio (3/10) duda que haya algo defendible en el tiempo; Producto y Ofertas (4/10) creen que el producto ya construido y el bajo costo de entrega dan margen para una oferta ganadora.

## The competition

| alternativa | tipo | precio | nota | fuente |
|---|---|---|---|---|
| Boxmagic | SaaS gimnasios (Chile) | desde $39.900 + IVA/mes (hasta 120 clientes activos); anual $382.900 + IVA; contrato mínimo 6 meses | reservas, planes, app de alumnos | https://www.boxmagicapp.com/ |
| AgendaPro | SaaS agenda | $15.900 / $34.900 / $54.900 / $249.900 + IVA/mes; pago online 2,99% + IVA + $100 por transacción | agenda, CRM, recordatorios, pagos | https://agendapro.com/cl/planes |
| WhatsApp + Excel + transferencia | sustituto | $0 | lo que usan muchos boxes chicos | panel |
| Agencia de software (Chile) | a medida | ~$64.000 por hora-hombre | cotiza por horas | https://www.2x3.cl/p/precios-desarrollo-software |
| Freelance (Chile) | a medida | mediana USD 27/h (mid), 35/h (senior), 48/h (strong senior) | contratos Q3 2026 | https://lemon.io/rate-calculator/chile/ |
| MVP SaaS con integraciones | a medida | USD 8.000–20.000, 6-10 semanas | rango de referencia | https://villelabs.pages.dev/blog/mvp-startup-cost-chile |

### El hueco
Los SaaS cobran para siempre, por tramo de alumnos, con marca ajena y comisión por pago. Nadie ofrece a un gimnasio chico o mediano **su propia app con su marca, sin cobro por alumno ni comisión extra, por una implementación que se paga con 3 a 5 años de lo que cuesta Boxmagic**, con soporte local por WhatsApp.

## The buyer panel

**0 buy · 20 pass** (0% buy) out of 20 simulated buyers. Seed 971026, so the same cards can be dealt again.

These are simulated buyers, not customers. Use this to find objections and weak spots, then confirm the big ones with real people before you spend.

### By segment

| group | buyers | buy rate |
| --- | ---: | ---: |
| Gimnasio mediano (200-500 alumnos), con administrador | 8 | 0% |
| Cadena chica o gimnasio con 2+ sedes | 3 | 0%  (thin) |
| Box o estudio chico (80-200 alumnos), dueño-coach | 9 | 0% |

### By buying behaviour

| group | buyers | buy rate |
| --- | ---: | ---: |
| Usa Boxmagic/AgendaPro y le molesta pagar mensualidad | 5 | 0%  (thin) |
| Todo por WhatsApp y transferencia | 4 | 0%  (thin) |
| Piensa en crecer | 2 | 0%  (thin) |
| Ya lo quemó un desarrollador | 2 | 0%  (thin) |
| Cuida la marca | 3 | 0%  (thin) |
| Cauteloso con la plata | 4 | 0%  (thin) |

### By income

| group | buyers | buy rate |
| --- | ---: | ---: |
| $75,231,000 and up | 7 | 0%  (thin) |
| $34,448,000 to $75,231,000 | 7 | 0%  (thin) |
| under $34,448,000 | 6 | 0%  (thin) |

### Why they pass

| reason | buyers | in their words |
| --- | ---: | --- |
| price | 12 | "Hice la cuenta un lunes: 4,5 millones son como siete años de Boxmagic, y encima después me cobran 90 lucas al mes de mantención, que es más de lo que pago hoy. Me salgo de un arriendo para entrar a otro más caro." (P001) · "Son más de 5 millones con IVA, casi dos meses de lo que gano, por algo que hoy resuelvo gratis con WhatsApp, Excel y transferencias. Con mis alumnos no me cambia la vida tanto como para endeudarme 12 meses con 420 mil más IVA." (P005) |
| trust | 8 | "Con WhatsApp, transferencia y la planilla ya cobro y lleno las clases, y cada lunes sé exactamente cuánto entró. Pagar 4,5 millones más IVA para que me cambien todo y quedar dependiendo de una empresa que no conozco no me cierra." (P002) · "Me gusta que no cobren por alumno, porque quiero abrir otra sede y eso escala bien. Pero no le paso 4,5 palos a alguien que no conozco sin ver otro box usándolo y sin saber quién me responde cuando algo se cae." (P003) |

### Why they buy

| reason | buyers | in their words |
| --- | ---: | --- |

### What would flip a no

- Que la mantención y el hosting cuesten menos de lo que pago hoy a Boxmagic (unas 30-35 lucas) con soporte garantizado por contrato, y ver dos o tres gimnasios de Santiago usándolo hace más de un año.
- Ver otro gimnasio de Santiago de mi tamaño usándola hace más de seis meses, con soporte por WhatsApp con tiempo de respuesta garantizado y que el primer año de mantención venga incluido.
- Ver la app funcionando en un box conocido de Santiago con varias sedes, y un plan de soporte con respuesta garantizada en fin de semana incluido en la mantención.
- Que las cuotas parten recién cuando la app esté funcionando en mi gimnasio, o pagar por avances entregados, y poder hablar con otro dueño de gimnasio en Santiago que ya la esté usando.
- Un plan mensual chico, tipo 50-60 mil al mes sin pago inicial grande, con soporte por WhatsApp incluido, y ver funcionando la app en otro box parecido al mío.
- Que la mantencion y hosting con soporte real fin de semana quede bajo lo que pago hoy (unos $40.000) y el pago inicial baje a algo como $2.000.000, o que me muestren un gimnasio parecido usandolo hace un año sin caidas.
- Ver la app funcionando en otro gimnasio de Santiago y hablar con el dueño, con un costo mensual fijo por escrito que incluya multi-sede.
- Cuotas de menos de $150.000 al mes todo incluido (hosting y mantención), o una versión más chica solo con reservas, pagos y mi marca a un precio pensado para boxes de 100 alumnos.
- Que el hosting y la mantención queden en 20-30 mil al mes o incluidos un par de años, y un pago inicial cercano a 2 millones en cuotas, para que el total a tres años me salga más barato que lo que pago hoy.
- Ver dos o tres gimnasios en Santiago usándolo hace más de un año y hablar con sus dueños, más una garantía de 12 meses incluida dentro de las cuotas.
- Un precio de entrada bajo de $1.5 millones o cuotas de menos de $150.000 al mes con hosting incluido, y ver otro box chico de Santiago usándola de verdad.
- Una mensualidad parecida a Boxmagic, tipo $60.000 a $80.000 todo incluido sin pago inicial grande, y ver la app funcionando en otro gimnasio de Santiago.

20 buyers gave all four price answers. Run founder-pricing's van_westendorp.py on the answers folder.

## Pricing

### 1. El precio
- **Plan Completo (lo que tiene Blood & Sand): $1.800.000 + IVA.** Es el único punto dentro del rango aceptable de los dos paneles (oferta 1: $0,80M–$3,00M; oferta 2: $0,60M–$2,00M) y coincide con el punto de indiferencia del panel 1 ($1,80M). El panel 2 rechazó $2,4M (sobre su máximo de $2,0M).
- CFO a $1,8M: contribución $1.020.000 por implementación (57%), margen 48%, utilidad año 1 $5,28M con 7 implementaciones. A $2,4M serían 61% y $9,48M, pero fuera del rango del panel 2.
- **Cuotas: 12 × $150.000 + IVA sin interés, desde que la app está en producción**, con el Plan Cuidado incluido mientras duren las cuotas (el panel pidió cuotas bajo $150.000 todo incluido).
- **Plan Cuidado: $35.000 + IVA/mes** después de las cuotas, bajo Boxmagic ($39.900 + IVA). La objeción principal del panel 2 fue "igual sigo pagando lo mismo que Boxmagic".

Si Blood & Sand quiere exclusividad (que no puedas revender la base), el precio sube: cobra la referencia de costo, no el precio de producto (ver cotizador: ~560 h a tarifa de mercado ≈ $14M; un punto razonable es $3,0M–$3,5M + IVA con licencia exclusiva).

### 2. Escalera
| plan | para quién | implementación | cuidado mensual |
|---|---|---:|---:|
| Esencial (reservas + pagos + marca) | box chico, dueño-coach | $1.000.000 + IVA | $25.000 + IVA |
| Completo | gimnasio mediano | $1.800.000 + IVA | $35.000 + IVA |
| Multisede | 2+ sedes | $2.800.000 + IVA | $60.000 + IVA |

Sin pago inicial: $99.000 + IVA/mes × 24 meses (cuidado incluido), luego $35.000.

### 3. Oferta de apertura
**Programa Cliente Fundador** (primeros 3 gimnasios, hasta el 31-03-2027): cuotas parten con la app funcionando + Plan Cuidado incluido durante las cuotas, a cambio de ser caso de referencia. Termina en esa fecha; sin "precio antes".

### 4. Qué testear con dueños reales
Plan Completo a **$1.500.000** vs **$1.800.000**, con 10 dueños cada uno (mensaje directo + demo de Blood & Sand). Medir cuántos piden propuesta formal. El panel simulado ancla en el precio que ve (bajó su rango cuando bajó la oferta): solo dueños reales cierran esta pregunta.
### 5. Objeciones textuales (top 3)
1. "4,5 millones son como siete años de Boxmagic, y encima después me cobran 90 lucas al mes de mantención" (P001)
2. "No le paso 4,5 palos a alguien que no conozco sin ver otro box usándolo y sin saber quién me responde cuando algo se cae." (P003)
3. "¿Qué pasa si Webpay falla un viernes en la noche?" (repetida por la mayoría)

## The offer

| problema (en palabras del comprador) | solución | valor | costo |
|---|---|---:|---:|
| Es caro de una | cuotas sin interés desde la puesta en marcha | 5 | 2 |
| ¿Y si no lo terminan? | cuotas parten con la app en producción; pago por hitos | 5 | 2 |
| ¿Webpay un viernes en la noche? | Plan Cuidado con monitoreo y respuesta a incidentes de pago | 5 | 2 |
| ¿Quién lo mantiene si te vas? | código + documentación + runbook entregados | 4 | 1 |
| La mantención cuesta más que Boxmagic | Plan Cuidado $45.000, igual a Boxmagic | 5 | 2 |
| ¿Mis alumnos van a instalar una app web? | guía de instalación + afiche QR + push de bienvenida | 3 | 1 |
| Migrar alumnos da lata | migración desde Excel/Boxmagic incluida | 4 | 2 |
| No conozco a nadie que lo use | demo en vivo de Blood & Sand + contacto del dueño | 5 | 1 |

- **Núcleo**: tu propia app de reservas y pagos con tu marca, funcionando en 6 semanas.
- **Bonos**: migración de alumnos; kit de lanzamiento (QR + push de bienvenida); 6 meses de Plan Cuidado (fundadores).
- **Garantía**: 3 meses de corrección de errores sin costo; si la app no está en producción en la fecha acordada, la primera cuota no se cobra hasta que lo esté.
- **Urgencia real**: 3 cupos de Cliente Fundador hasta el 31-03-2027 (capacidad real de una persona con jornada completa).

### Ecuación de valor (antes → después, 1-10)
| elemento | antes | después | qué lo mueve |
|---|---:|---:|---|
| Resultado soñado | 6 | 7 | marca propia, sin cobro por alumno |
| Probabilidad percibida | 2 | 6 | demo real, cuotas contra entrega, soporte por escrito |
| Tiempo al resultado | 5 | 6 | 6 semanas + migración incluida |
| Esfuerzo y sacrificio | 3 | 7 | cuotas de $200k, cuidado al precio de Boxmagic |

Re-test pendiente: volver a correr el panel con esta oferta (mismo seed 971026).

## The numbers

Every number below comes from the input file. Nothing is looked up or guessed.

### One implementación (gimnasio)

| line | per implementación (gimnasio) |
| --- | ---: |
| Price | $1,800,000.00 |
| Adaptación y marca: 40 h x $15.000 (costo de oportunidad propio, estimado) | -$600,000.00 |
| Puesta en marcha: dominio, VPS primer mes, certificación Webpay asistida (estimado) | -$60,000.00 |
| Migración de alumnos y capacitación: 8 h x $15.000 (estimado) | -$120,000.00 |
| **Contribution** (what each implementación (gimnasio) leaves to pay the fixed costs) | **$1,020,000.00** (57%) |

### The margin that matters

Fixed costs: $155,000 a month (Herramientas de desarrollo con IA (estimado ~USD 100) $95,000, Servidor demo + repositorio + correo (estimado) $20,000, Contador / boletas (estimado) $40,000).

- **Break-even: 1 implementación (gimnasio)s a day.** Below that you lose money every month.
- **Profit margin at your plan** (1 a day): **48%** of every sale, after every cost.

### Year 1, month by month

| month | implementación (gimnasio)s a day | revenue | profit | cumulative (after $375,000 startup) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | $1,800,000 | $865,000 | $490,000 |
| 2 | 0 | $0 | -$155,000 | $335,000 |
| 3 | 0 | $0 | -$155,000 | $180,000 |
| 4 | 1 | $1,800,000 | $865,000 | $1,045,000 |
| 5 | 0 | $0 | -$155,000 | $890,000 |
| 6 | 1 | $1,800,000 | $865,000 | $1,755,000 |
| 7 | 0 | $0 | -$155,000 | $1,600,000 |
| 8 | 1 | $1,800,000 | $865,000 | $2,465,000 |
| 9 | 0 | $0 | -$155,000 | $2,310,000 |
| 10 | 1 | $1,800,000 | $865,000 | $3,175,000 |
| 11 | 1 | $1,800,000 | $865,000 | $4,040,000 |
| 12 | 1 | $1,800,000 | $865,000 | $4,905,000 |

- **Year 1 operating profit: $5,280,000** on $12,600,000 of revenue.
- After the $375,000 startup spend: $4,905,000.
- Startup money earned back: month 1.
- Cash you need before it pays for itself: **$375,000**.

### What if

| scenario | margin at plan | break-even a day | year 1 profit |
| --- | ---: | ---: | ---: |
| Base plan | 48% | 1 | $5,280,000 |
| Price -10% | 42% | 1 | $4,020,000 |
| Volume -20% | 46% | 1 | $3,852,000 |
| Unit costs +15% | 42% | 1 | $4,461,000 |

No red flags in these numbers. They are only as good as the inputs: check every cost against a real quote.

## Not done yet

- Marketing: run /founder-marketing
- Brand: run /founder-brand
- Operations: run /founder-ops
- Launch plan: run /founder-launch

_The panel is simulated buyers and the numbers are projections from your inputs. Confirm demand with real customers and costs with real quotes before you spend. Not financial, legal or tax advice._
