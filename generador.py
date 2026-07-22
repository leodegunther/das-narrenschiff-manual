#!/usr/bin/env python3
"""
Generador de la Guía de uso Das Narrenschiff.
Vuelve a construir TODAS las páginas a partir de una sola definición
de módulos, para evitar inconsistencias entre archivos.
"""
import os, re

RAIZ = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# Definición de los módulos. La mayoría con 4 subítems
# (Qué es / Crear / Editar información / Relaciones); los
# módulos 9, 10 y 11 tienen un comportamiento distinto y se
# simplificaron aparte (ver más abajo). "Inicio del sistema"
# no lleva número — es una sola página, no un tema con CRUD.
# ============================================================
# subitems: (num, slug, título-en-menú)
SUBITEMS_BASE = lambda art_sust: [
    (1, "que-es", f"¿Qué es {art_sust}?"),
    (2, "crear", f"Crear {art_sust}"),
    (3, "editar-informacion", "Editar información"),
    (4, "relaciones", "Relaciones"),
]

MODULOS = [
    dict(num=0, nombre="Inicio del sistema", metafora=None, folder="inicio-sistema",
         sin_numero=True,
         subitems=[(1, "que-ocurre-al-abrir", "¿Qué ocurre al abrir el sistema?")]),
    dict(num=1, nombre="Establecimientos", metafora="Nodos", folder="establecimientos",
         subitems=SUBITEMS_BASE("un establecimiento")),
    dict(num=2, nombre="Líneas de trabajo", metafora="Flujos", folder="lineas-trabajo",
         subitems=SUBITEMS_BASE("una línea de trabajo")),
    dict(num=3, nombre="Proyectos", metafora="Trayectorias", folder="proyectos",
         subitems=SUBITEMS_BASE("un proyecto")),
    dict(num=4, nombre="Tareas", metafora="Movimientos", folder="tareas",
         subitems=SUBITEMS_BASE("una tarea")),
    dict(num=5, nombre="Subtareas", metafora="Rutas", folder="subtareas",
         subitems=SUBITEMS_BASE("una subtarea")),
    dict(num=6, nombre="Contactos", metafora="Vínculos", folder="contactos",
         subitems=SUBITEMS_BASE("un contacto")),
    dict(num=7, nombre="Recursos", metafora="Repositorios", folder="recursos",
         subitems=SUBITEMS_BASE("un recurso")),
    dict(num=8, nombre="Comentarios", metafora="Citas", folder="comentarios",
         subitems=SUBITEMS_BASE("un comentario")),
    dict(num=9, nombre="Campos de saberes", metafora="Archipiélagos", folder="campos-saberes",
         subitems=[(1, "que-es", "¿Qué es un campo de saberes?"),
                   (2, "crear", "Crear un campo de saberes")]),
    dict(num=10, nombre="Revisión de literatura", metafora="Cofres", folder="revision-literatura",
         subitems=[(1, "que-es", "¿Qué es una revisión de literatura?"),
                   (2, "crear", "Crear una revisión de literatura")]),
    dict(num=11, nombre="Ficheros", metafora="Mareas", folder="ficheros",
         subitems=[(1, "que-es", "¿Qué es un fichero?"),
                   (2, "ejemplos-de-uso", "Ejemplos de uso")]),
    dict(num=12, nombre="Otros", metafora="Cajón de sastre", folder="otros",
         subitems=[(1,"que-incluye","¿Qué incluye este apartado?")]),
]

def archivo_de(modulo, sub_num):
    slug = next(s[1] for s in modulo["subitems"] if s[0] == sub_num)
    return f"{modulo['num']}-{sub_num}-{slug}.html"

# ============================================================
# Contenido real. Se autogenera vacío (título + espacio en blanco)
# para TODOS los subítems de MODULOS — el autor lo llena desde
# generador.py directamente, editando cuerpo/nota de cada entrada.
# ============================================================
CONTENIDO = {

    # ======================================================================
    # Inicio del sistema | sin metáfora
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO ¿Qué ocurre al abrir el sistema? — ¿Qué ocurre al abrir el sistema?
    # ------------------------------------------------------------------
    (0,1): dict(
        cuerpo='''<p>
                Al abrir el sistema, antes de que puedas empezar a trabajar, ocurren varias verificaciones automáticas en segundo plano:
            </p>
            <ul class="lista-relaciones">
                <li><strong>Auditoría de huérfanos</strong> — si han pasado más de 15 días desde la última revisión, el sistema pregunta si quieres auditar registros que quedaron sin relación completa (Establecimiento, Línea, Proyecto o Tarea faltante).</li>
                <li><strong>Verificación de subtareas del día</strong> — se muestra una pantalla con las subtareas de hoy y de ayer antes de continuar hacia la Agenda.</li>
                <li><strong>Copia de respaldo</strong> — se genera una copia de seguridad rotativa mientras trabajas, sin que tengas que hacer nada.</li>
            </ul>''',
        nota='''Falta confirmar el detalle exacto de "inicialización de plantillas" mencionado por el autor -- no está documentado todavía si es una verificación automática al abrir, o algo que ocurre solo la primera vez que se instala el sistema. Verificar y actualizar este texto en cuanto se confirme.'''
    ),
    # FIN ¿Qué ocurre al abrir el sistema?
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 1 — Establecimientos | Nodos
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 1.1 — ¿Qué es un establecimiento?
    # ------------------------------------------------------------------
    (1,1): dict(
        cuerpo='''


<p>
                Un establecimiento o nodo es un contenedor de información. Constituye el punto de partida en la construcción del sistema. Este registro compila las diferentes instancias con las que se tiene algún tipo de relación sean públicas o privadas, gubernamentales o no gubernamentales. </p>
<p> 
En términos técnicos cada registro funciona como un nodo que permite la construcción de una red en expansión al enlazar, cruzar y heredar información relacionada con los otros componentes del sistema sean líneas de trabajo, proyectos, tareas, subtareas, etc.             
            </p>


        ''',
        nota='''

        '''
    ),
    # FIN 1.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 1.2 — Crear un establecimiento
    # ------------------------------------------------------------------
    (1,2): dict(
        cuerpo='''
<p>La creación de un establecimiento o nodo comienza con la creación de un nuevo registro. </p>

        ''',
        nota='''

        '''
    ),
    # FIN 1.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 1.3 — Editar información
    # ------------------------------------------------------------------
    (1,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 1.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 1.4 — Relaciones
    # ------------------------------------------------------------------
    (1,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 1.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 2 — Líneas de trabajo | Flujos
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 2.1 — ¿Qué es una línea de trabajo?
    # ------------------------------------------------------------------
    (2,1): dict(
        cuerpo=''' Las líneas de trabajo | flujos abren las posibilidades a la navegación.

        ''',
        nota='''

        '''
    ),
    # FIN 2.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 2.2 — Crear una línea de trabajo
    # ------------------------------------------------------------------
    (2,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 2.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 2.3 — Editar información
    # ------------------------------------------------------------------
    (2,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 2.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 2.4 — Relaciones
    # ------------------------------------------------------------------
    (2,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 2.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 3 — Proyectos | Trayectorias
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 3.1 — ¿Qué es un proyecto?
    # ------------------------------------------------------------------
    (3,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 3.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 3.2 — Crear un proyecto
    # ------------------------------------------------------------------
    (3,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 3.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 3.3 — Editar información
    # ------------------------------------------------------------------
    (3,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 3.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 3.4 — Relaciones
    # ------------------------------------------------------------------
    (3,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 3.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 4 — Tareas | Movimientos
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 4.1 — ¿Qué es una tarea?
    # ------------------------------------------------------------------
    (4,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 4.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 4.2 — Crear una tarea
    # ------------------------------------------------------------------
    (4,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 4.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 4.3 — Editar información
    # ------------------------------------------------------------------
    (4,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 4.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 4.4 — Relaciones
    # ------------------------------------------------------------------
    (4,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 4.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 5 — Subtareas | Rutas
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 5.1 — ¿Qué es una subtarea?
    # ------------------------------------------------------------------
    (5,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 5.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 5.2 — Crear una subtarea
    # ------------------------------------------------------------------
    (5,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 5.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 5.3 — Editar información
    # ------------------------------------------------------------------
    (5,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 5.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 5.4 — Relaciones
    # ------------------------------------------------------------------
    (5,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 5.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 6 — Contactos | Vínculos
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 6.1 — ¿Qué es un contacto?
    # ------------------------------------------------------------------
    (6,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 6.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 6.2 — Crear un contacto
    # ------------------------------------------------------------------
    (6,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 6.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 6.3 — Editar información
    # ------------------------------------------------------------------
    (6,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 6.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 6.4 — Relaciones
    # ------------------------------------------------------------------
    (6,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 6.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 7 — Recursos | Repositorios
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 7.1 — ¿Qué es un recurso?
    # ------------------------------------------------------------------
    (7,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 7.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 7.2 — Crear un recurso
    # ------------------------------------------------------------------
    (7,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 7.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 7.3 — Editar información
    # ------------------------------------------------------------------
    (7,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 7.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 7.4 — Relaciones
    # ------------------------------------------------------------------
    (7,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 7.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 8 — Comentarios | Citas
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 8.1 — ¿Qué es un comentario?
    # ------------------------------------------------------------------
    (8,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 8.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 8.2 — Crear un comentario
    # ------------------------------------------------------------------
    (8,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 8.2
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 8.3 — Editar información
    # ------------------------------------------------------------------
    (8,3): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 8.3
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 8.4 — Relaciones
    # ------------------------------------------------------------------
    (8,4): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 8.4
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 9 — Campos de saberes | Archipiélagos
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 9.1 — ¿Qué es un campo de saberes?
    # ------------------------------------------------------------------
    (9,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 9.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 9.2 — Crear un campo de saberes
    # ------------------------------------------------------------------
    (9,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 9.2
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 10 — Revisión de literatura | Cofres
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 10.1 — ¿Qué es una revisión de literatura?
    # ------------------------------------------------------------------
    (10,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 10.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 10.2 — Crear una revisión de literatura
    # ------------------------------------------------------------------
    (10,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 10.2
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 11 — Ficheros | Mareas
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 11.1 — ¿Qué es un fichero?
    # ------------------------------------------------------------------
    (11,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 11.1
    # ------------------------------------------------------------------

    # ------------------------------------------------------------------
    # INICIO 11.2 — Ejemplos de uso
    # ------------------------------------------------------------------
    (11,2): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 11.2
    # ------------------------------------------------------------------

    # ======================================================================
    # MÓDULO 12 — Otros | Cajón de sastre
    # ======================================================================

    # ------------------------------------------------------------------
    # INICIO 12.1 — ¿Qué incluye este apartado?
    # ------------------------------------------------------------------
    (12,1): dict(
        cuerpo='''''',
        nota=''''''
    ),
    # FIN 12.1
    # ------------------------------------------------------------------





}

CONSTRUIDOS = set(CONTENIDO.keys())


# ============================================================
# Fragmentos fijos de plantilla (extraídos del diseño ya aprobado)
# ============================================================
PRE = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Das Narrenschiff — 1.1 ¿Qué es un establecimiento?</title>
<style>html{background-color:#DDB4A6;}</style>
<link rel="stylesheet" href="../../css/estilos.css">
</head>
<body>
<div class="contenedor">
    <header>
        <div class="titulo">
            <h1>Das Narrenschiff</h1>
            <h2>Guía de uso — Cartografía del saber</h2>
        </div>

        <form class="busqueda" role="search">
            <svg viewBox="0 0 512 512"><path fill="currentColor" d="M416 208c0 45.9-14.9 88.3-40 122.7L502.6 457.4c12.5 12.5 12.5 32.8 0 45.3s-32.8 12.5-45.3 0L330.7 376c-34.4 25.2-76.8 40-122.7 40C93.1 416 0 322.9 0 208S93.1 0 208 0S416 93.1 416 208zM208 352a144 144 0 1 0 0-288 144 144 0 1 0 0 288z"/></svg>
            <input type="search" placeholder="Buscar tema…" aria-label="Buscar tema">
        </form>
    </header>

    <main>
        '''

POST = '''
    </main>

    <footer>
        <strong>Das Narrenschiff</strong> — Guía de uso · v0.1 · Inicio: julio de 2026
    </footer>
</div>

<script src="../../js/app.js"></script>
</body>
</html>
'''

def ruta_relativa(desde_modulo, hacia_modulo, hacia_folder, hacia_archivo):
    """Calcula el href entre dos páginas de módulo (ambas dentro de temas/<folder>/)."""
    if desde_modulo == hacia_modulo:
        return hacia_archivo
    return f"../{hacia_folder}/{hacia_archivo}"

def render_sidebar(activo_num=None, activo_sub=None, es_index=False):
    partes = ['<aside>\n            <h3>Índice de la guía</h3>\n            <ul>']
    for m in MODULOS:
        sin_numero = m.get("sin_numero", False)
        abierto = ' class="abierto"' if m["num"] == activo_num else ''
        partes.append(f'                <li{abierto}>')
        partes.append(f'                    <a href="#" class="modulo-toggle">')
        if sin_numero:
            partes.append(f'                        {m["nombre"]}')
        else:
            partes.append(f'                        <span class="modulo-num">{m["num"]}.</span> {m["nombre"]}')
        partes.append('                        <svg class="chevron" viewBox="0 0 512 512"><path fill="currentColor" d="M233.4 406.6c12.5 12.5 32.8 12.5 45.3 0l192-192c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0L256 338.7 86.6 169.4c-12.5-12.5-32.8-12.5-45.3 0s-12.5 32.8 0 45.3l192 192z"/></svg>')
        partes.append('                    </a>')
        partes.append('                    <ul>')
        for (snum, slug, stitulo) in m["subitems"]:
            texto = stitulo if sin_numero else f"{m['num']}.{snum} {stitulo}"
            construido = (m["num"], snum) in CONSTRUIDOS
            lleno = construido and bool(CONTENIDO[(m["num"], snum)]["cuerpo"].strip())
            es_activo = (m["num"] == activo_num and snum == activo_sub)
            clases = []
            if es_activo: clases.append("activo")
            if lleno: clases.append("lleno")
            cls = f' class="{" ".join(clases)}"' if clases else ''
            archivo = f"{m['num']}-{snum}-{slug}.html"
            if not construido:
                partes.append(f'                        <li{cls}><span class="sublink-pendiente">{texto}</span></li>')
            elif es_index:
                partes.append(f'                        <li{cls}><a href="temas/{m["folder"]}/{archivo}">{texto}</a></li>')
            else:
                href = ruta_relativa(activo_num, m["num"], m["folder"], archivo)
                partes.append(f'                        <li{cls}><a href="{href}">{texto}</a></li>')
        partes.append('                    </ul>')
        partes.append('                </li>')
    partes.append('            </ul>\n        </aside>')
    return "\n".join(partes)

def render_pagina_modulo(m, snum, slug, stitulo):
    datos = CONTENIDO[(m["num"], snum)]
    sin_numero = m.get("sin_numero", False)
    prefijo_css_js = "../../"
    titulo_pagina = stitulo if sin_numero else f"{m['num']}.{snum} {stitulo}"
    pre = PRE.replace(
        re.search(r'<title>.*?</title>', PRE).group(0),
        f'<title>Das Narrenschiff — {titulo_pagina}</title>'
    )

    sidebar = render_sidebar(activo_num=m["num"], activo_sub=snum)

    metafora_html = f' <span class="metafora">| {m["metafora"]}</span>' if m["metafora"] else ''

    cuerpo_html = datos["cuerpo"] if datos["cuerpo"].strip() else '<p class="contenido-vacio">&nbsp;</p>'

    nota_html = ''
    if datos["nota"].strip():
        nota_html = f'''
            <div class="nota">
                <strong>Nota de desarrollo</strong>
                <p>{datos["nota"]}</p>
            </div>'''

    if sin_numero:
        ruta_migas = f'Inicio &gt; {m["nombre"]}'
        h2_html = f'<h2>{m["nombre"]}{metafora_html}</h2>'
        h3_html = f'<h3>{stitulo}</h3>'
    else:
        ruta_migas = f'Inicio &gt; {m["nombre"]} &gt; {m["num"]}.{snum}'
        h2_html = f'<h2>{m["num"]}. {m["nombre"]}{metafora_html}</h2>'
        h3_html = f'<h3>{m["num"]}.{snum} {stitulo}</h3>'

    encabezado = f'''<section class="contenido">
            <div class="ruta">{ruta_migas}</div>

            <div class="modulo-encabezado">
                {h2_html}
            </div>

            {h3_html}

            {cuerpo_html}
{nota_html}
'''

    # Navegación anterior / siguiente dentro del mismo módulo
    idx = [s[0] for s in m["subitems"]].index(snum)
    subitems = m["subitems"]
    if idx > 0:
        p_num, p_slug, _ = subitems[idx-1]
        if (m["num"], p_num) in CONSTRUIDOS:
            prev_html = f'<a href="{m["num"]}-{p_num}-{p_slug}.html">← Anterior</a>'
        else:
            prev_html = '<span class="boton-desactivado">← Anterior</span>'
    else:
        prev_html = '<span class="boton-desactivado">← Anterior</span>'

    if idx < len(subitems) - 1:
        n_num, n_slug, _ = subitems[idx+1]
        if (m["num"], n_num) in CONSTRUIDOS:
            next_html = f'<a href="{m["num"]}-{n_num}-{n_slug}.html">Siguiente →</a>'
        else:
            next_html = '<span class="boton-desactivado">Siguiente →</span>'
    else:
        next_html = '<span class="boton-desactivado">Siguiente →</span>'

    navegacion = f'''            <div class="navegacion">
                {prev_html}
                <a href="../../index.html">Índice</a>
                {next_html}
            </div>
        </section>'''

    return pre + sidebar + "\n\n        " + encabezado + navegacion + POST

def escribir(path, contenido):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(contenido)

def generar_todo():
    generados = []
    for m in MODULOS:
        for (snum, slug, stitulo) in m["subitems"]:
            if (m["num"], snum) not in CONSTRUIDOS:
                continue
            html = render_pagina_modulo(m, snum, slug, stitulo)
            archivo = f"{m['num']}-{snum}-{slug}.html"
            ruta = os.path.join(RAIZ, "temas", m["folder"], archivo)
            escribir(ruta, html)
            generados.append(ruta)
    return generados

def render_index():
    pre = PRE.replace(
        re.search(r'<title>.*?</title>', PRE).group(0),
        '<title>Das Narrenschiff — Guía de uso</title>'
    ).replace('href="../../css/estilos.css"', 'href="css/estilos.css"')

    sidebar = render_sidebar(activo_num=None, activo_sub=None, es_index=True)

    contenido = '''<section class="contenido">
            <div class="ruta">Inicio</div>

            <div class="modulo-encabezado">
                <h2>Das Narrenschiff — Cartografía del saber</h2>
            </div>

            <h3>Bienvenid@</h3>

            <p>
                Esta cartografía documenta la arquitectura conceptual y técnica del sistema "Das Narrenschiff" (desarrollado con la aplicación FileMaker). Modela un viaje de exploración y diálogo con el saber, sea como logro o producto de la condición humana. Se trata de Un saber paradójico, en el que abundan tanto las certezas como incertidumbres que, en su conjunto, permiten avanzar en el saber. La aplicación toma su nombre de la conocida obra satírica de Sebastian Brant -del mismo nombre (1495). 
</p>

<p>

"Das Narrenschiff" es una "aplicación" para realizar actividades académicas - investigación, docencia o extension - tanto de forma lineal como relacional. Cada módulo del sistema se presenta bajo bajo una lógica formal - establecimiento, líneas de trabajo, proyectos y, otra, metafórica — nodos, flujos, trayectorias —. Esta ultima extiende la comprensión acerca de cómo se relaciona la información entre sí. La imagen 1 muestra la estructura organizacional del sistema: 
            </p>
<figure class="figura">
<img src="Img/EstOrg.jpg" width="551" height="228" alt="organización y estructura del sistema"/>
<figcaption><strong>Imagen 1: Estructura | organización del sistema</strong></figcaption>
</figure>

<p>El desarrollo de "Das Narrenschiff" fue posible gracias a la lectura de manuales, cursos y análisis de código. También a la revisión de literatura y a las conversaciones con las y los colegas, a la lectura atenta de materiales de investigación y de otros materiales que fueron traducidos como memorias auxiliares o guías de apoyo.

 </p>


<p>
Usa el índice de la izquierda para navegar por los 12 módulos. Cada uno se despliega en 6 subtemas: qué es, cómo crearlo, cómo editarlo, sus relaciones con otros módulos y ejemplos de uso.
</p>

 <p>
 
                <b>Bibliografía</b>
<ul class="lista-relaciones">
<li> Ahrens, S. (2020). El método Zettelkasten. Cómo tomar notas de forma eficaz para impulsar la esctitura y el aprendizaje de esutdiantes, académicos y escritores de no ficción (G. Carmona, Trans.). Create Space Independent Publishing Platf. </li>
<li> Bourdieu, P. (1999/2000). Intelectuales, política y poder (A. Gutiérrez, Trans.; 1a ed.). Eudeba. </li>
<li>Brant, S. (1998). La nave de los necios. Akal. (Original work published 1495) </li>
<li> Mills, C. W. (2004). La imaginación sociológica (F. M. Torner, Trans.). Fondo de Cultura Económica. (Original work published 1959) </li>
<li>Munro, M. (2019). Learn FileMaker Pro 19: The Comprehensive Guide to Building Custom Databases. Apress. </li>

</ul>
           
</p>

 <p>
    <div class="nota"> 
                <strong>Nota de desarrollo</strong>
                <p>Esta guía está en construcción permanente. Consúltela en <a href="https://leodegunther.github.io/das-narrenschiff-manual/index.html">Cartografía Das Narrenschiff</a></p>
            </div> 
</p>
            
        </section>'''

    post = POST.replace('src="../../js/app.js"', 'src="js/app.js"')

    return pre + sidebar + "\n\n        " + contenido + post

if __name__ == "__main__":
    archivos = generar_todo()
    print(f"Generados {len(archivos)} archivos de módulos:")
    for a in archivos:
        print(" -", a.replace(RAIZ + "/", ""))

    escribir(os.path.join(RAIZ, "index.html"), render_index())
    print("Generado index.html")
