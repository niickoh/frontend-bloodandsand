"""Builds cotizacion.html from cotizacion.src.html + the founder pack outputs. Run: py -3 build_artifact.py"""
import json, glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "cotizacion.src.html"), encoding="utf-8").read()


def answers(folder):
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, folder, "answers", "*.json"))):
        a = json.load(open(f, encoding="utf-8"))
        out.append([a["price_too_cheap"], a["price_cheap"], a["price_expensive"], a["price_too_expensive"]])
    return out


def buys(folder):
    fs = glob.glob(os.path.join(HERE, folder, "answers", "*.json"))
    return f"{sum(json.load(open(f, encoding='utf-8'))['buys'] for f in fs)}/{len(fs)}"


def vw(md):
    t = open(os.path.join(HERE, md), encoding="utf-8").read()
    g = lambda k: round(float(re.search(rf"\| {k} \| \$([\d.]+)", t).group(1)))
    return {"pmc": g("PMC"), "opp": g("OPP"), "ipp": g("IPP"), "pme": g("PME")}


V1, V2 = vw("pricing-curve.md"), vw("pricing-curve-v2.md")
M = lambda n: "$" + f"{n:,.0f}".replace(",", ".")

A = {}
A["RESUMEN"] = f"""
<p><b>Cobra a Blood &amp; Sand $1.800.000 + IVA</b> ($2.142.000 con IVA). Ofrécelo en <b>12 cuotas de $150.000 + IVA sin interés</b> ($178.500 con IVA) que empiezan cuando la app está en producción, con el Plan Cuidado incluido mientras duren las cuotas. Después, Plan Cuidado a <b>$35.000 + IVA al mes</b>. Al contado, 5% de descuento.</p>
<p>Por qué: $1,8M es el único precio dentro del rango aceptable de los dos paneles simulados ({M(V1['pmc'])}–{M(V1['pme'])} y {M(V2['pmc'])}–{M(V2['pme'])}), coincide con el punto de indiferencia del primero ({M(V1['ipp'])}) y le deja al CFO 57% de contribución por gimnasio. La cuota de $150.000 y el cuidado bajo Boxmagic responden las dos objeciones de precio que más se repitieron.</p>
<p><span class="chip warn">Veredicto del plan: Not yet</span> Los números cierran (utilidad año 1 de $5,28M con 7 gimnasios), pero 0 de 20 compradores simulados compraron en ambas ofertas. El freno no es solo el precio: es la confianza. Blood &amp; Sand es la pieza que lo destraba: un dueño real que pueda decir "funciona y cobra".</p>
<p><b>Esta semana:</b> cerrar con Blood &amp; Sand en estas condiciones y pedirle a cambio que sea referencia (números reales de reservas y pagos después de 60 días).</p>
<p class="note">El panel son compradores simulados y los números son proyecciones: confírmalos con dueños reales. No es asesoría tributaria ni legal; revisa con un contador si emites factura o boleta de honorarios.</p>"""

A["DIRECTORIO"] = """
<table><thead><tr><th>Lente</th><th>Puntaje</th><th>Voto</th><th>Lo que más le preocupa</th></tr></thead><tbody>
<tr><td>Ofertas</td><td>4/10</td><td>Fund if</td><td>La probabilidad percibida es casi nula: proveedor desconocido, sin referencias.</td></tr>
<tr><td>Monopolio</td><td>3/10</td><td>Fund if</td><td>Nada es difícil de copiar; compite con SaaS que cuestan una fracción.</td></tr>
<tr><td>Producto</td><td>4/10</td><td>Fund if</td><td>Es un proyecto a medida, no un producto; nadie es dueño del soporte.</td></tr></tbody></table>
<p><b>Riesgos que repitieron:</b> soporte de una sola persona ("¿quién responde si Webpay falla un viernes?"), comparación directa con el precio de Boxmagic, y vender una lista de funciones en vez de un resultado.</p>
<p><b>Condiciones antes de vender a otro gimnasio:</b></p>
<ul><li>Caso Blood &amp; Sand con cifras reales y un dueño que recomiende.</li>
<li>Soporte por escrito: tiempos de respuesta, monitoreo de pagos y plan B (documentación + manual de operación).</li>
<li>Precio dentro del rango del panel, o entrada baja con mensualidad bajo Boxmagic.</li>
<li>Un producto estándar con una promesa de una frase.</li>
<li>Revisar lo que no se ve: pruebas de pagos y reembolsos, respaldos y seguridad.</li></ul>
<p><b>La versión más fuerte que ve el directorio:</b> no "desarrollo a medida de $4,5M", sino un producto propio para gimnasios con implementación de $1–3M y un cuidado mensual bajo Boxmagic, partiendo con Blood &amp; Sand como cliente fundador y apuntando a gimnasios que piensan abrir otra sede.</p>"""

A["COMPETENCIA"] = """
<table><thead><tr><th>Alternativa</th><th>Precio</th><th>Nota</th></tr></thead><tbody>
<tr><td><a href="https://www.boxmagicapp.com/" target="_blank" rel="noopener">Boxmagic</a></td><td>desde $39.900 + IVA/mes (hasta 120 alumnos activos)</td><td>contrato mínimo 6 meses; anual $382.900 + IVA</td></tr>
<tr><td><a href="https://agendapro.com/cl/planes" target="_blank" rel="noopener">AgendaPro</a></td><td>$15.900 a $249.900 + IVA/mes</td><td>pago online 2,99% + IVA + $100 por transacción</td></tr>
<tr><td>WhatsApp + Excel + transferencia</td><td>$0</td><td>lo que usan muchos boxes chicos; el rival más difícil</td></tr>
<tr><td><a href="https://www.2x3.cl/p/precios-desarrollo-software" target="_blank" rel="noopener">Agencia en Chile</a></td><td>~$64.000 por hora</td><td>cotiza por horas</td></tr>
<tr><td><a href="https://lemon.io/rate-calculator/chile/" target="_blank" rel="noopener">Freelance en Chile</a></td><td>USD 27/h (mid) · 35/h (senior)</td><td>medianas Q3 2026</td></tr>
<tr><td><a href="https://villelabs.pages.dev/blog/mvp-startup-cost-chile" target="_blank" rel="noopener">MVP SaaS con integraciones</a></td><td>USD 8.000–20.000</td><td>6 a 10 semanas</td></tr></tbody></table>
<p><b>El hueco:</b> los SaaS cobran para siempre, por tramo de alumnos, con marca ajena y comisión por pago. Nadie ofrece a un gimnasio chico o mediano su propia app con su marca, sin cobro por alumno ni comisión extra, por una implementación que se paga con unos 3 a 4 años de Boxmagic, con soporte local por WhatsApp.</p>
<p><b>Lo que vale tu trabajo a precio de mercado:</b> construir esto desde cero son ~560 horas (front Angular ~6.700 líneas, API Go ~6.000 líneas, dos pasarelas, push, Docker). A $25.000/h serían ~$14M. No es un precio "antes": es la razón por la que $1,8M solo funciona si la licencia es no exclusiva y puedes revender la base.</p>"""

A["PANEL"] = f"""
<p>20 dueños simulados de gimnasios en Santiago (boxes chicos, gimnasios medianos y cadenas con 2+ sedes), con el mismo reparto de cartas en las dos rondas.</p>
<table><thead><tr><th>Ronda</th><th>Oferta</th><th>Compran</th><th>Rango aceptable</th><th>Motivo principal</th></tr></thead><tbody>
<tr><td>1</td><td>$4.500.000 + IVA o 12 × $420.000; mantención $90.000</td><td>{buys('panel')}</td><td>{M(V1['pmc'])} – {M(V1['pme'])}</td><td>precio (12), confianza (8)</td></tr>
<tr><td>2</td><td>$2.400.000 + IVA o 12 × $200.000 contra entrega; cuidado $45.000; demo de Blood &amp; Sand</td><td>{buys('panel-v2')}</td><td>{M(V2['pmc'])} – {M(V2['pme'])}</td><td>precio (10), confianza (7)</td></tr></tbody></table>
<p><b>Lo que la ronda 2 resolvió:</b> la objeción de las cuotas y el "¿y si no la terminan?" (gustó que las cuotas partan con la app funcionando).</p>
<p><b>Lo que sigue frenando, en sus palabras:</b></p>
<blockquote>"Me ofrecen dejar de arrendar, pero igual termino pagando $45.000 al mes por el Plan Cuidado, lo mismo que pago hoy en Boxmagic, y encima $2.400.000."</blockquote>
<blockquote>"Ya pagué una web que quedó botada y el programador desapareció. No firmo nada este mes sin antes hablar con el dueño de Blood &amp; Sand."</blockquote>
<blockquote>"La oferta nunca dice que soporte varias sedes." (dueños con 2+ sedes)</blockquote>
<p><b>Qué los haría cambiar de opinión:</b> hablar con el dueño de Blood &amp; Sand y ver alumnos reales pagando; cuidado mensual bajo $40.000 o incluido el primer año; cuotas bajo $150.000 todo incluido; por escrito, que funciona con varias sedes; una cláusula de que no se paga cuota si la app no funciona.</p>
<p class="note">Los compradores simulados anclan en el precio que ven: el rango bajó cuando bajó la oferta. Úsalo para elegir qué probar, no como prueba. El 0% es una cota superior a la baja: los modelos tienden a ser complacientes, y aun así nadie compró.</p>"""

A["PRECIO"] = f"""
<table><thead><tr><th>Punto</th><th>Ronda 1</th><th>Ronda 2</th><th>Qué significa</th></tr></thead><tbody>
<tr><td>Demasiado barato (PMC)</td><td>{M(V1['pmc'])}</td><td>{M(V2['pmc'])}</td><td>bajo esto, desconfían de la calidad</td></tr>
<tr><td>Menor resistencia (OPP)</td><td>{M(V1['opp'])}</td><td>{M(V2['opp'])}</td><td>tantos lo ven barato como caro</td></tr>
<tr><td>Indiferencia (IPP)</td><td>{M(V1['ipp'])}</td><td>{M(V2['ipp'])}</td><td>tantos dicen ganga como caro</td></tr>
<tr><td>Demasiado caro (PME)</td><td>{M(V1['pme'])}</td><td>{M(V2['pme'])}</td><td>sobre esto, no compran</td></tr></tbody></table>
<p><b>Escalera para otros gimnasios</b> (Blood &amp; Sand entra como Completo):</p>
<table><thead><tr><th>Plan</th><th>Para quién</th><th>Implementación</th><th>Cuidado / mes</th></tr></thead><tbody>
<tr><td>Esencial: reservas, pagos y marca</td><td>box chico, dueño-coach</td><td>$1.000.000 + IVA</td><td>$25.000 + IVA</td></tr>
<tr><td>Completo: todo lo de Blood &amp; Sand</td><td>gimnasio mediano</td><td>$1.800.000 + IVA</td><td>$35.000 + IVA</td></tr>
<tr><td>Multisede</td><td>2 o más sedes</td><td>$2.800.000 + IVA</td><td>$60.000 + IVA</td></tr></tbody></table>
<p>Sin pago inicial: $99.000 + IVA al mes por 24 meses con cuidado incluido, luego $35.000.</p>
<p><b>Si Blood &amp; Sand pide exclusividad</b> (que no revendas la base), cobra como proyecto a medida: entre $3.000.000 y $3.500.000 + IVA, con licencia exclusiva. Con licencia no exclusiva, $1,8M.</p>
<p><b>Qué probar con dueños reales:</b> Completo a $1.500.000 vs $1.800.000, con 10 dueños cada uno (mensaje directo + demo de Blood &amp; Sand). Mide cuántos piden propuesta formal.</p>"""

A["OFERTA"] = """
<p><b>Nombre:</b> "Tu app, tu marca, sin arriendo".</p>
<ul><li><b>Núcleo:</b> tu propia app de reservas y pagos con tu marca, funcionando en 6 semanas.</li>
<li><b>Bonos:</b> migración de alumnos desde Excel o Boxmagic; kit de lanzamiento (afiche QR para instalarla + push de bienvenida); Plan Cuidado incluido mientras pagas las cuotas.</li>
<li><b>Garantía:</b> 3 meses de corrección de errores sin costo; ninguna cuota se cobra si la app no está en producción.</li>
<li><b>Contra "¿y si te vas?":</b> código, documentación y manual de operación entregados; cualquier desarrollador Angular/Go puede seguir.</li>
<li><b>Urgencia real:</b> 3 cupos de Cliente Fundador hasta el 31-03-2027 (es tu capacidad real con jornada completa).</li></ul>
<table><thead><tr><th>Ecuación de valor (1-10)</th><th>Antes</th><th>Después</th><th>Qué lo mueve</th></tr></thead><tbody>
<tr><td>Resultado soñado</td><td>6</td><td>7</td><td>marca propia, sin cobro por alumno</td></tr>
<tr><td>Probabilidad percibida</td><td>2</td><td>5</td><td>demo real, cuotas contra entrega; falta una referencia hablando</td></tr>
<tr><td>Tiempo al resultado</td><td>5</td><td>6</td><td>6 semanas + migración incluida</td></tr>
<tr><td>Esfuerzo y sacrificio</td><td>3</td><td>6</td><td>cuota de $150.000 con cuidado incluido</td></tr></tbody></table>
<p><b>Lo que la ronda 2 enseñó para la próxima versión:</b> decir por escrito que soporta varias sedes, bajar el cuidado bajo Boxmagic ($35.000) e incluirlo durante las cuotas.</p>"""

A["NUMEROS"] = """
<p>Unidad: una implementación en un gimnasio nuevo, reutilizando la base de Blood &amp; Sand. Costos marcados como estimados; reemplázalos por los tuyos.</p>
<table><thead><tr><th>Precio neto</th><th>Contribución</th><th>Margen</th><th>Utilidad año 1 (7 gimnasios)</th></tr></thead><tbody>
<tr><td>$1.500.000</td><td>$720.000 (48%)</td><td>38%</td><td>$3.180.000</td></tr>
<tr><td><b>$1.800.000</b></td><td><b>$1.020.000 (57%)</b></td><td><b>48%</b></td><td><b>$5.280.000</b></td></tr>
<tr><td>$2.400.000</td><td>$1.620.000 (68%)</td><td>61%</td><td>$9.480.000</td></tr>
<tr><td>$3.000.000</td><td>$2.220.000 (74%)</td><td>69%</td><td>$13.680.000</td></tr></tbody></table>
<ul><li><b>Costo por gimnasio (estimado):</b> adaptación y marca 40 h × $15.000 = $600.000; migración y capacitación 8 h = $120.000; puesta en marcha $60.000.</li>
<li><b>Fijos al mes (estimado):</b> herramientas de IA $95.000, servidor demo $20.000, contador $40.000 = $155.000.</li>
<li><b>Para partir:</b> $375.000 (demo pública + documentación y manual de soporte).</li>
<li><b>A $1,8M, qué pasa si:</b> precio −10% → utilidad $4,02M; volumen −20% → $3,85M; costos +15% → $4,46M. Ningún escenario pierde plata.</li>
<li><b>Lo que no está en la tabla:</b> el Plan Cuidado. Con 7 gimnasios a $35.000 son $245.000 al mes desde el año 2, contra ~$15.000 de servidor por gimnasio.</li>
<li><b>La línea a vigilar:</b> tus horas. Cada gimnasio son ~48 h tuyas; con jornada completa, más de uno al mes no cabe.</li></ul>"""

A["LANZAMIENTO"] = """
<ul><li><b>Semana 1:</b> cerrar Blood &amp; Sand ($1,8M, 12 × $150.000, cuidado incluido). Contrato con cláusula de cuotas contra entrega y permiso para usarlo como referencia.</li>
<li><b>Semana 2:</b> activar monitoreo de pagos y respaldos; escribir el manual de operación de una página ("si Webpay falla, pasa esto").</li>
<li><b>Semanas 3 y 4:</b> grabar una demo de 60 segundos con la app de Blood &amp; Sand en un celular real. Pedir al dueño 3 números a los 60 días: reservas online, planes pagados en la app y horas de administración ahorradas.</li>
<li><b>Después de 60 días:</b> escribir a 20 dueños por Instagram (boxes de combate, fuerza y funcional de Santiago) y por recomendación del dueño de Blood &amp; Sand. Mitad a $1,5M, mitad a $1,8M. La meta es que pidan una propuesta formal, no que compren al primer mensaje.</li></ul>
<p><b>Mensajes que responden objeciones reales:</b> "Tu app con tu marca, sin pagar por alumno" · "No pagas ninguna cuota hasta que esté funcionando" · "Habla con el dueño de Blood &amp; Sand antes de decidir" · "Cuidado mensual $35.000, menos que Boxmagic".</p>
<p class="note">Marketing, marca, operación y lanzamiento van resumidos aquí. Las skills completas de esas áreas no se corrieron; puedes pedirlas aparte.</p>"""

out = src.replace("__PANEL_V1__", json.dumps(answers("panel"))).replace("__PANEL_V2__", json.dumps(answers("panel-v2")))
out = out.replace("__VW_V1__", json.dumps(V1)).replace("__VW_V2__", json.dumps(V2))
out = out.replace("__BUY_V1__", buys("panel")).replace("__BUY_V2__", buys("panel-v2"))
for k, v in A.items():
    assert "`" not in v and "${" not in v, k
    out = out.replace(f"__A_{k}__", v.strip())
assert "__" not in re.sub(r"__proto__", "", out.split('<script id="main">')[1]).replace("_blank", ""), "placeholder left"
open(os.path.join(HERE, "cotizacion.html"), "w", encoding="utf-8").write(out)
print("ok", len(out), V1, V2, buys("panel"), buys("panel-v2"))
