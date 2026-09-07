#!/usr/bin/env python3
"""
Generador de la Guía de uso Archipiélagos del saber.
Vuelve a construir TODAS las páginas a partir de una sola definición
de módulos, para evitar inconsistencias entre archivos.

VERSIÓN CON ARQUITECTURAS (3 niveles): el índice lateral ahora agrupa
los módulos bajo tres grandes categorías —Arquitectura conceptual,
Arquitectura técnica y Arquitectura operativa—, cada una con su propia
lista de módulos numerados desde 1. La numeración de un módulo NO es
única por sí sola: lo único globalmente único es su `folder` (nombre
de carpeta), así que toda comparación de "misma página"/"misma
carpeta" se hace por folder, nunca por número de módulo.
"""
import os, re

RAIZ = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# Subítems estándar para los módulos operativos "de catálogo"
# (Establecimientos, Líneas de trabajo, Proyectos, Tareas,
# Subtareas, Contactos, Recursos, Comentarios). Antes tenían 4
# subítems (Qué es / Crear / Editar información / Relaciones);
# ahora solo 2 — "Editar información" y "Relaciones" se retiran,
# y "Crear" se fusiona con "Editar" en un solo apartado. El
# título ya no repite el nombre del módulo (antes "¿Qué es un
# establecimiento?", ahora "¿Qué es?" a secas — el nombre del
# módulo ya da ese contexto en el encabezado de la página).
# ============================================================
SUBITEMS_ESTANDAR = [
    (1, "que-es", "¿Qué son?"),
    (2, "crear-y-editar", "Crear y editar"),
]

# ============================================================
# ARQUITECTURA CONCEPTUAL — 11 módulos, cada uno de una sola
# página (enlace directo en el sidebar, sin submenú). La
# numeración profunda del esquema original (1.1, 1.4.1, 1.6.2,
# etc.) NO se convierte en nodos de menú separados — vive DENTRO
# de cada página como subtítulos internos (<h4>), porque este
# contenido se lee como texto continuo (una tesis/documento), no
# como temas de referencia independientes. Ver GUÍA DE SUBTÍTULOS
# INTERNOS más abajo para el detalle completo de cada módulo.
# ============================================================
MODULOS_CONCEPTUAL = [
    dict(num=1, nombre="Resumen", metafora=None, folder="conceptual-resumen",
         subitems=[(1, "resumen", "Resumen")]),
    dict(num=2, nombre="Palabras clave", metafora=None, folder="conceptual-palabras-clave",
         subitems=[(1, "palabras-clave", "Palabras clave")]),
    dict(num=3, nombre="Abstract", metafora=None, folder="conceptual-abstract",
         subitems=[(1, "abstract", "Abstract")]),
    dict(num=4, nombre="Keywords", metafora=None, folder="conceptual-keywords",
         subitems=[(1, "keywords", "Keywords")]),
    dict(num=5, nombre="Introducción", metafora=None, folder="conceptual-introduccion",
         subitems=[(1, "introduccion", "Introducción")]),
    dict(num=6, nombre="Problema de investigación", metafora=None, folder="conceptual-problema-investigacion",
         subitems=[(1, "problema-de-investigacion", "Problema de investigación")]),
    dict(num=7, nombre="Orientador teórico", metafora=None, folder="conceptual-orientador-teorico",
         subitems=[(1, "orientador-teorico", "Orientador teórico")]),
    dict(num=8, nombre="Orientador metodológico", metafora=None, folder="conceptual-orientador-metodologico",
         subitems=[(1, "orientador-metodologico", "Orientador metodológico")]),
    dict(num=9, nombre="Resultados y discusión", metafora=None, folder="conceptual-resultados-discusion",
         subitems=[(1, "resultados-y-discusion", "Resultados y discusión")]),
    dict(num=10, nombre="Conclusiones", metafora=None, folder="conceptual-conclusiones",
         subitems=[(1, "conclusiones", "Conclusiones")]),
    dict(num=11, nombre="Bibliografía", metafora=None, folder="conceptual-bibliografia",
         subitems=[(1, "bibliografia", "Bibliografía")]),
]

# ------------------------------------------------------------------
# GUÍA DE SUBTÍTULOS INTERNOS — Arquitectura conceptual
# Al escribir el cuerpo de estos dos módulos, usar <h4> para cada
# punto de la lista (conserva el esquema numerado original completo,
# solo que como subtítulos DENTRO de la página en vez de nodos de
# menú aparte):
#
# Módulo 6 — "Problema de investigación":
#   <h4>1.1 Contexto</h4>
#   <h4>1.2 Revisión de la literatura</h4>
#   <h4>1.3 Enunciación del problema</h4>
#   <h4>1.4 Pregunta principal</h4>
#     <h5>1.4.1 Preguntas particulares</h5>
#   <h4>1.5 Supuestos de investigación</h4>
#   <h4>1.6 Objetivos de investigación</h4>
#     <h5>1.6.1 Objetivo general</h5>
#     <h5>1.6.2 Objetivos particulares</h5>
#   <h4>1.7 Justificación</h4>
#
# Módulo 8 — "Orientador metodológico":
#   <h4>3.1 Descripción de la metodología</h4>
#   <h4>3.2 Técnicas de recolección y análisis de la información</h4>
#   <h4>3.3 Participantes</h4>
#   <h4>3.4 Consideraciones éticas</h4>
# ------------------------------------------------------------------

# ============================================================
# ARQUITECTURA TÉCNICA — 7 módulos, mismo criterio: la numeración
# profunda (hasta 1.1.1.4) vive como subtítulos internos dentro de
# cada fase, no como nodos de menú separados.
# ============================================================
MODULOS_TECNICA = [
    dict(num=1, nombre="Diseño de archipiélagos del saber", metafora=None, folder="tecnica-diseno",
         subitems=[(1, "diseno", "Diseño de archipiélagos del saber")]),
    dict(num=2, nombre="Fase de análisis", metafora=None, folder="tecnica-fase-analisis",
         subitems=[(1, "fase-analisis", "Fase de análisis")]),
    dict(num=3, nombre="Fase de diseño", metafora=None, folder="tecnica-fase-diseno",
         subitems=[(1, "fase-diseno", "Fase de diseño")]),
    dict(num=4, nombre="Fase de desarrollo", metafora=None, folder="tecnica-fase-desarrollo",
         subitems=[(1, "fase-desarrollo", "Fase de desarrollo")]),
    dict(num=5, nombre="Fase de implementación", metafora=None, folder="tecnica-fase-implementacion",
         subitems=[(1, "fase-implementacion", "Fase de implementación")]),
    dict(num=6, nombre="Conclusiones", metafora=None, folder="tecnica-conclusiones",
         subitems=[(1, "conclusiones", "Conclusiones")]),
    dict(num=7, nombre="Bibliografía", metafora=None, folder="tecnica-bibliografia",
         subitems=[(1, "bibliografia", "Bibliografía")]),
]

# ------------------------------------------------------------------
# GUÍA DE SUBTÍTULOS INTERNOS — Arquitectura técnica
#
# Módulo 1 — "Diseño de archipiélagos del saber" (introducción general):
#   <h4>1.1 Fases del diseño, desarrollo, implementación y evaluación</h4>
#   (panorama breve de las 4 fases que siguen, cada una ya es su propio módulo)
#
# Módulo 2 — "Fase de análisis":
#   <h4>1.1.1 Fase de análisis</h4>
#     <h5>1.1.1.1 Análisis</h5>
#     <h5>1.1.1.2 Análisis de los requerimientos técnicos</h5>
#     <h5>1.1.1.3 Requerimientos del sistema</h5>
#     <h5>1.1.1.4 Herramientas de apoyo (sub-aplicaciones)</h5>
#
# Módulo 3 — "Fase de diseño":
#   <h4>1.2 Fase 2: Diseño</h4>
#     <h5>1.2.1 Diseño de interacciones</h5>
#       <h6>1.2.1.2 Selección de contenidos</h6>
#       <h6>1.2.1.3 Selección de estrategias</h6>
#       <h6>1.2.1.4 Evaluación</h6>
#     <h5>1.2.2 Diseño hipermedia</h5>
#       <h6>1.2.2.1 Interfaz</h6>
#       <h6>1.2.2.2 Hipertexto, nodos y enlaces</h6>
#       <h6>1.2.2.3 Audio</h6>
#       <h6>1.2.2.4 Animación</h6>
#       <h6>1.2.2.5 Imágenes</h6>
#
# Módulo 4 — "Fase de desarrollo":
#   <h4>1.3 Fase 3: Desarrollo</h4>
#     <h5>1.3.1 Desarrollo de la estructura del hipermedia</h5>
#     <h5>1.3.2 Desarrollo de los contenidos</h5>
#
# Módulo 5 — "Fase de implementación":
#   <h4>1.4 Fase 4: Implementación</h4>
# ------------------------------------------------------------------

# ============================================================
# ARQUITECTURA OPERATIVA — los 14 módulos de uso del sistema.
#   1  Inicio del sistema        (1 subítem — página única)
#   2  Interfaz                  (1 subítem — página única, nueva)
#   3–10  Establecimientos … Comentarios  (2 subítems c/u, SUBITEMS_ESTANDAR)
#  11–14  Campos de saberes … Otros       (quedan como estaban)
# ============================================================
MODULOS_OPERATIVA = [
    dict(num=1, nombre="Inicio del sistema", metafora=None, folder="inicio-sistema",
         subitems=[(1, "que-ocurre-al-abrir", "¿Qué ocurre al abrir el sistema?")]),
    dict(num=2, nombre="Interfaz", metafora=None, folder="interfaz",
         subitems=[(1, "que-es", "¿Qué es la interfaz?")]),
    dict(num=3, nombre="Establecimientos", metafora="Nodos", folder="establecimientos",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=4, nombre="Líneas de trabajo", metafora="Flujos", folder="lineas-trabajo",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=5, nombre="Proyectos", metafora="Trayectorias", folder="proyectos",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=6, nombre="Tareas", metafora="Movimientos", folder="tareas",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=7, nombre="Subtareas", metafora="Rutas", folder="subtareas",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=8, nombre="Contactos", metafora="Vínculos", folder="contactos",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=9, nombre="Recursos", metafora="Repositorios", folder="recursos",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=10, nombre="Comentarios", metafora="Citas", folder="comentarios",
         subitems=SUBITEMS_ESTANDAR),
    dict(num=11, nombre="Campos de saberes", metafora="Archipiélagos", folder="campos-saberes",
         subitems=[(1, "que-es", "¿Qué es un campo de saberes?"),
                   (2, "crear", "Crear un campo de saberes")]),
    dict(num=12, nombre="Revisión de literatura", metafora="Cofres", folder="revision-literatura",
         subitems=[(1, "que-es", "¿Qué es una revisión de literatura?"),
                   (2, "crear", "Crear una revisión de literatura")]),
    dict(num=13, nombre="Ficheros", metafora="Mareas", folder="ficheros",
         subitems=[(1, "que-es", "¿Qué es un fichero?"),
                   (2, "ejemplos-de-uso", "Ejemplos de uso")]),
    dict(num=14, nombre="Otros", metafora="Cajón de sastre", folder="otros",
         subitems=[(1, "que-incluye", "¿Qué incluye este apartado?")]),
]

# ============================================================
# Las tres arquitecturas — nivel superior del índice lateral.
# `clave` identifica la arquitectura de forma única (para saber
# cuál rama del menú abrir); `modulos` es la lista de módulos de
# esa arquitectura, cada uno numerado desde 1 dentro de la suya.
# ============================================================
ARQUITECTURAS = [
    dict(clave="conceptual", nombre="Arquitectura conceptual", modulos=MODULOS_CONCEPTUAL),
    dict(clave="tecnica", nombre="Arquitectura técnica", modulos=MODULOS_TECNICA),
    dict(clave="operativa", nombre="Arquitectura operativa", modulos=MODULOS_OPERATIVA),
]

def archivo_de(modulo, sub_num):
    slug = next(s[1] for s in modulo["subitems"] if s[0] == sub_num)
    return f"{modulo['num']}-{sub_num}-{slug}.html"

# ================================================================================
# HELPERS DE CONTENIDO ACADÉMICO — notas al pie, citas, epígrafe, bibliografía.
#
# Por qué existen: escribir <li id="notaN"> y <a href="#notaN"> a mano en dos
# lugares distintos del texto es fácil de desincronizar (un ID duplicado, un
# href que quedó apuntando al número equivocado tras copiar/pegar, un <li>
# sin cerrar). Estas funciones generan siempre el HTML correcto a partir de
# datos simples (texto, número), así ese tipo de error deja de ser posible.
#
# Uso típico dentro de un cuerpo='''...''':
#
#     'Archipiélagos del saber ofrece una curaduría' + cita_nota(7) + ' para...'
#     ...
#     epigrafe("Es necesario aprender a navegar...", cita_num=1)
#     ...
#     bibliografia([
#         "Ahrens, S. (2020). El método Zettelkasten...",
#         "Bunge, M. (1999). Buscar la filosofía...",
#     ])
#     ...
#     notas_al_pie([
#         "Morin, E. (1999). Los 7 saberes necesarios...",
#         "Glissant, E. d. (2020). Treatise on the whole-world...",
#     ])
#
# El número de cada nota lo decide el ORDEN en la lista que se le pasa a
# notas_al_pie() — la nota 1 es el primer elemento, la nota 2 el segundo,
# etc. cita_nota(N) y notas_al_pie(...) hay que mantenerlos consistentes a
# mano en cuanto al ORDEN en que aparecen citados en el texto (esto no se
# puede generar solo sin saber en qué orden el autor va citando cada una).
# ================================================================================

def cita_nota(numero):
    """Superíndice que cita una nota al pie, p. ej. cita_nota(3) -> ³ enlazado
    a #nota3. Usar SIEMPRE esta función en vez de escribir el <sup> a mano —
    así el número mostrado y el destino del enlace nunca pueden desincronizarse."""
    return f'<sup><a href="#nota{numero}">{numero}</a></sup>'

def notas_al_pie(lista_notas):
    """Genera la sección completa de notas al pie a partir de una lista de
    strings (el texto de cada nota, en el mismo orden que sus citas en el
    texto). Los <li id="notaN"> se numeran automáticamente según la posición
    en la lista — nunca hay que escribir el número a mano, así que no puede
    haber IDs duplicados ni <li> mal cerrados."""
    items = "\n".join(
        f'    <li id="nota{i}">\n      {texto}\n      <a href="#top">↩</a>\n    </li>'
        for i, texto in enumerate(lista_notas, start=1)
    )
    return f'<section class="pie-notas">\n  <hr>\n  <ol>\n{items}\n  </ol>\n</section>'

def epigrafe(texto, cita_num=None):
    """Genera el <div class="epigrafe">. Si cita_num se especifica, agrega el
    superíndice de cita al final (mismo mecanismo que cita_nota, sin riesgo
    de desincronizarlo)."""
    nota_html = cita_nota(cita_num) if cita_num is not None else ''
    return f'<div class="epigrafe">{texto}{nota_html}</div>'

def bibliografia(lista_entradas):
    """Genera el bloque de bibliografía a partir de una lista de strings (una
    referencia completa por elemento). Evita los <p></p> vacíos sueltos que
    aparecen al copiar/pegar entradas a mano y dejar alguna en blanco —
    cualquier entrada vacía o solo espacios se descarta automáticamente."""
    items = "\n".join(f"<p>{e}</p>" for e in lista_entradas if e.strip())
    return f'<div class="contenidobiblio">\n<b>Bibliografía</b>\n\n{items}\n</div>'

# ================================================================================
# PLANTILLAS DE COMPONENTES — copiar y pegar dentro de cualquier cuerpo='''...'''
# Reemplazar solo lo que dice EN_MAYÚSCULAS. No pegar comillas triples (''') aquí
# dentro de un cuerpo — rompe la cadena.
# ================================================================================
#
# VIDEO (YouTube) — usar siempre /embed/, nunca /watch?v=:
#
#     <div class="video-embed">
#         <iframe src="https://www.youtube-nocookie.com/embed/ID_DEL_VIDEO" title="TÍTULO DEL VIDEO" allowfullscreen></iframe>
#     </div>
#
# IMAGEN — la ruta es relativa desde el archivo temas/<modulo>/<archivo>.html,
# así que casi siempre empieza con ../../img/ (dos niveles hacia arriba):
#
#     <figure class="figura">
#         <img src="../../img/NOMBRE_DE_LA_IMAGEN.jpg" alt="DESCRIPCIÓN DE LA IMAGEN">
#         <figcaption>TEXTO OPCIONAL DEBAJO DE LA IMAGEN</figcaption>
#     </figure>
#
# ENLACE A DOCUMENTO (PDF, Word, etc.):
#
#     <a class="enlace-archivo" href="../../docs/NOMBRE_DEL_ARCHIVO.pdf" target="_blank">TEXTO DEL ENLACE</a>
#
# AUDIO (entrevista, podcast, clase grabada):
#
#     <div class="audio-embed">
#         <p class="audio-titulo">TÍTULO O DESCRIPCIÓN DEL AUDIO</p>
#         <audio controls src="../../audio/NOMBRE_DEL_ARCHIVO.mp3"></audio>
#     </div>
#
# ================================================================================

# ============================================================
# Contenido — vacío para TODOS los subítems (plantilla lista
# para volver a escribirse desde cero). Clave: (arquitectura,
# num_modulo, num_subitem) — la arquitectura entra en la clave
# porque el número de módulo YA NO es único por sí solo (cada
# arquitectura numera sus propios módulos desde 1).
# ============================================================
CONTENIDO = {
    # ======================================================================
    # ARQUITECTURA CONCEPTUAL
    # ======================================================================
    # 1.1 Resumen — Resumen
    ("conceptual", 1, 1): dict(cuerpo='''
	<p>"Archipiélagos del saber" tiene por objetivo </P>
	
	
        ''', nota='''
        '''),
    # 2.1 Palabras clave — Palabras clave
    ("conceptual", 2, 1): dict(cuerpo='''
	<p> Saber, Filemaker<sup>1</sup>, Investigación, Escritura,  </p>
	
	
	
        ''', nota='''
        '''),
    # 3.1 Abstract — Abstract
    ("conceptual", 3, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 4.1 Keywords — Keywords
    ("conceptual", 4, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 5.1 Introducción — Introducción
    ("conceptual", 5, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 6.1 Problema de investigación — Problema de investigación
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> para 1.1-1.7, <h5> para 1.4.1/1.6.1/1.6.2
    ("conceptual", 6, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 7.1 Orientador teórico — Orientador teórico
    ("conceptual", 7, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 8.1 Orientador metodológico — Orientador metodológico
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> para 3.1-3.4
    ("conceptual", 8, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 9.1 Resultados y discusión — Resultados y discusión
    ("conceptual", 9, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 10.1 Conclusiones — Conclusiones
    ("conceptual", 10, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 11.1 Bibliografía — Bibliografía
    ("conceptual", 11, 1): dict(cuerpo='''
        ''', nota='''
        '''),

    # ======================================================================
    # ARQUITECTURA TÉCNICA
    # ======================================================================
    # 1.1 Diseño de archipiélagos del saber — Diseño de archipiélagos del saber
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> para 1.1 (panorama de las 4 fases)
    ("tecnica", 1, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 2.1 Fase de análisis — Fase de análisis
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> 1.1.1, <h5> para 1.1.1.1-1.1.1.4
    ("tecnica", 2, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 3.1 Fase de diseño — Fase de diseño
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> 1.2, <h5> 1.2.1/1.2.2, <h6> para los .1-.5 de cada una
    ("tecnica", 3, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 4.1 Fase de desarrollo — Fase de desarrollo
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> 1.3, <h5> 1.3.1/1.3.2
    ("tecnica", 4, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 5.1 Fase de implementación — Fase de implementación
    # Ver GUÍA DE SUBTÍTULOS INTERNOS arriba — <h4> 1.4
    ("tecnica", 5, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 6.1 Conclusiones — Conclusiones
    ("tecnica", 6, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 7.1 Bibliografía — Bibliografía
    ("tecnica", 7, 1): dict(cuerpo='''
        ''', nota='''
        '''),

    # ======================================================================
    # ARQUITECTURA OPERATIVA
    # ======================================================================
    # 1.1 ¿Qué ocurre al abrir el sistema? — Inicio del sistema
    ("operativa", 1, 1): dict(cuerpo='''
	
	<p>Cada vez que el sistema inicia se realizan algunas verificaciones automáticas. Solo debes esperar a que el proceso termine. Abajo se enuncian: </p>
	
	<ul class="Lista-relaciones">
	<li> <strong> Inicio de la aplicación </strong>: al iniciar el sistema se solicita el usuario y la clave de acceso</li>	
	</ul>
	
		<figure class="figura">
<img src="../../Img/1_1.png" width="551" height="228" alt="Acceso al sistema: Acceso"/>
<figcaption><strong>Imagen : Acceso al sistema: Acceso</strong></figcaption>
</figure>
	
	<ul class="Lista-relaciones">
	
	<li> <strong> Auditoria </strong>: cada 15 días, el sistema pregunta si quieres auditar registros que quedaron sin una relación completa (Establecimiento, Línea, Proyecto, Tarea o subtarea faltante)</li>
	</ul>
	
		<figure class="figura">
<img src="../../Img/1_2.png" width="551" height="228" alt="Procesos de verificación automática: auditoría"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: auditoría</strong></figcaption>
</figure>

<figure class="figura">

<img src="../../Img/1_3.png" width="551" height="228" alt="Procesos de verificación automática: auditoría resultados"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: auditoria resultados</strong></figcaption>
</figure>
	
	<ul class="Lista-relaciones">
	
	<li> <strong> Copia de respaldo </strong>: durante inicio, el sistema crea una copia de seguridad rotativa (de 1 a 5), cada vez que llega a 5 vuelve a comenzar.</li>
	
	</ul>
	<figure class="figura">
<img src="../../Img/1_4.png" width="551" height="228" alt="Procesos de verificación automática: creación de copia de respaldo"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: creación de copia de respaldo</strong></figcaption>
</figure>
	
		<figure class="figura">
<img src="../../Img/1_4b.png" width="551" height="228" alt="Procesos de verificación automática: creación de copia de respaldo: copia creada"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: creación de copia de respaldo: copia creada</strong></figcaption>
</figure>
	
	
	<ul class="Lista-relaciones">
	
	<li> <strong> Verificación de instalación</strong>: se verifica la instalación de las guías de escritura. Este proceso ocurre una vez.</li>
	</ul>
	
	<figure class="figura">
<img src="../../Img/1_5.png" width="551" height="228" alt="Procesos de verificación automática: Restauración de guiones de escritura"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: Restauración de guiones de escritura</strong></figcaption>
</figure>
	
	<ul class="Lista-relaciones">
	
	<li> <strong> Verificación de subtareas del día </strong>: se muestra una pantalla con las subtareas del día o anteriores.</li>
	
	</ul>
	
<figure class="figura">
<img src="../../Img/1_6.png" width="551" height="228" alt="Procesos de verificación automática: Subtarea del día"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: Subtarea del día</strong></figcaption>
</figure>
	
	<ul class="Lista-relaciones">
	
	<li> <strong> Continuar hacia Agenda  </strong>: para continuar hacia hacia la Agenda, haz clic en el botón [Continuar]</li>
	</ul>
	
	<figure class="figura">
<img src="../../Img/1_7.png" width="551" height="228" alt="Procesos de verificación automática: Continuar a agenda"/>
<figcaption><strong>Imagen : Interfaz: Procesos de verificación automatica: Continuar a agenda</strong></figcaption>
</figure>
	
	











	
	
        ''', nota='''
        '''),
    # 2.1 ¿Qué es la interfaz? — Interfaz
    ("operativa", 2, 1): dict(cuerpo='''
	<p>La <strong> interfaz </strong> es un mecanismo que permite la comunicación entre el usuario y la aplicación. Se representa a través de mensajes textuales, botones, cuadros de diálogos o ventanas que es su conjunto orientan sobre a) el lugar en que el usuario se encuentra dentro de la aplicación, b) sobre procesos que están ocurriendo y, c) además, permite contruir cursos de accion dentro de ella (navegación). Su diseño compositivo permite una descarga cognitiva a través de una práctica relativamente corta. </p>
	<p>Abajo se presentan algunos ejemplos </p>
	
	<p>
	La imagen <strong>2.1: Interfaz. Agenda </strong> presenta diferentes botones y cuadros de diálogo para navegar o registrar información dentro de ella (cada botón al colocarse sobre él proporciona información). Así, por ej., la barra horiontal (ver numeral 3) permite navegar a cada uno de los subcomponentes de la aplicación: establecimiento, línes de trabajo, proyectos, etc.; mientras que la barra horizontal (numeral 4), permite desplegar el calendario en sus diferentes formatos. Funcionan con un clic. Al hacer clic en el numeral 5, (cualquier recuadro de fecha del calendario) se despliega una ventana flotante para registrar subtareas (captura de eventos). Más adelante se presentan sus componentes.
	</p>
	
	<figure class="figura">
<img src="../../Img/2_1.jpg" width="651" height="328" alt="Procesos de verificación automática: Continuar a agenda"/>
<figcaption><strong>Imagen 2.1. Interfaz. Agenda [pantalla de inicio] </strong></figcaption>
</figure>
	
	<p>
	La imagen <strong> 2.1.1: Interfaz. Establecimentos | Nodos </strong>. Presenta, al igual que la imagen 2.1, diferentes botones y cuadros de diálogo para navegar o registrar información dentro de ella. El diseño de esta interfaz es similar para los componentes del sistema: líneas de trabajo, proyecto, tareas, subtareas, contactos, recursos y comentarios, de aquí en adelante solo presentaremos los botones que ofrecen nueva información. </p>
	
	
	Los botones del 7 al 18 (descripción en la barra lateral derecha), permiten realizar operaciones habituales: 
	<ul>
	<li>
	(7) borrar un registro. </li>
	<li>
	(8) permite navegar hacia la agenda. </li>
	<li>
	(9) al hacer clic se realiza una copia de seguriddad. </li> 
	<li>
	(10) navegar hacia un listado de establecimientos, líneas de trabajo, etc.</li>
	<li>
	(11) mostrar todos los registros (esta es una operación necesaria ya que la aplicación filtra de manera habitual registros en función de su procedencia y oculta otros), con esta operación se vuelven a mostrar todos los registros disponibles. </li>
	<li>
	(12) captura de fichas, se activa una ventana flotante para capturar fichas de trabajo (más adelante se presentan sus componentes</li>
	<li>
	(13) guias de la aplicación despliega un sitio externo con la guía conceptual, operativa y práctica de la aplicación. </li>
	<li>
	(14) las diferentes flechas permiten el desplazamiento entre los registros: (14) primero, (15) anterior, (17) siguiente, (18) último. </li>
	<li>
	(16) permite la creación de un nuevo registro. </li>
	<li>
	(19) permite introducir texto para buscar dentro de la aplicación. Al escribir en el texto haga clic en la tecla "tab" para activar la búsqueda. (20) es un botón que limpia el espacio de búsqueda. </li>
	<li>
	(21) despliega el menú princiapl del sistema. Al hacer clic en alguno de los títulos se navega hacia el subcomponente requerido. Muestra, además, otros desplazamientos: campos de conocimientos, revisión de literatura y ficheros.</li> 
	<li>
	(22) Campos autodescriptivos. Ahí se registra la información que se solicita. (para que funcione se debe crear un registro con antelación (botón 15).</li>
	<li>
	Al hacer clic en (23) se despliega una ventana flotante, ahí se captura la dirección de internet del establecimiento.</li>
	<li>(24) se puebla automáticamente con la información que se va capturando.</li> 
	<li> (25) Activa una ventana flotante para elegir o capturar un contacto.</li>
	</ul>
	
		<figure class="figura">
<img src="../../Img/2.1.1.jpg" width="651" height="328" alt="Procesos de verificación automática: Continuar a agenda"/>
<figcaption><strong>Imagen 2.1.1 Interfaz. Establecimientos | Nodos</strong></figcaption>
</figure>






        ''', nota='''
        '''),
    # 3.1 ¿Qué son? — Establecimientos
    ("operativa", 3, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 3.2 Crear y editar — Establecimientos
    ("operativa", 3, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 4.1 ¿Qué son? — Líneas de trabajo
    ("operativa", 4, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 4.2 Crear y editar — Líneas de trabajo
    ("operativa", 4, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 5.1 ¿Qué son? — Proyectos
    ("operativa", 5, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 5.2 Crear y editar — Proyectos
    ("operativa", 5, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 6.1 ¿Qué son? — Tareas
    ("operativa", 6, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 6.2 Crear y editar — Tareas
    ("operativa", 6, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 7.1 ¿Qué son? — Subtareas
    ("operativa", 7, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 7.2 Crear y editar — Subtareas
    ("operativa", 7, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 8.1 ¿Qué son? — Contactos
    ("operativa", 8, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 8.2 Crear y editar — Contactos
    ("operativa", 8, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 9.1 ¿Qué son? — Recursos
    ("operativa", 9, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 9.2 Crear y editar — Recursos
    ("operativa", 9, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 10.1 ¿Qué son? — Comentarios
    ("operativa", 10, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 10.2 Crear y editar — Comentarios
    ("operativa", 10, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 11.1 ¿Qué es un campo de saberes? — Campos de saberes
    ("operativa", 11, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 11.2 Crear un campo de saberes — Campos de saberes
    ("operativa", 11, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 12.1 ¿Qué es una revisión de literatura? — Revisión de literatura
    ("operativa", 12, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 12.2 Crear una revisión de literatura — Revisión de literatura
    ("operativa", 12, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 13.1 ¿Qué es un fichero? — Ficheros
    ("operativa", 13, 1): dict(cuerpo='''
        ''', nota='''
        '''),
    # 13.2 Ejemplos de uso — Ficheros
    ("operativa", 13, 2): dict(cuerpo='''
        ''', nota='''
        '''),
    # 14.1 ¿Qué incluye este apartado? — Otros
    ("operativa", 14, 1): dict(cuerpo='''
        ''', nota='''
        '''),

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
<title>Archipiélagos del saber — Guía</title>
<style>html{background-color:#DDB4A6;}</style>
<link rel="stylesheet" href="../../css/estilos.css">
</head>
<body>
<div class="contenedor">
    <header>
        <div class="titulo">
            <h1>Archipiélagos del saber</h1>
            <h2>Guía — conceptual, técnica y operativa</h2>
			<h2> Leonel De Gunther D. - Universidad de Sonora </h2>
			<h2> Departamento de Bellas Artes </h2>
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
        <strong>Archipiélagos del saber</strong> — Guía conceptual, técnica y operativa · v0.1 · Inicio: julio de 2026
    </footer>
</div>

<script>window.PROFUNDIDAD_SITIO = "../../";</script>
<script src="../../js/busqueda-indice.js"></script>
<script src="../../js/app.js"></script>
</body>
</html>
'''

def ruta_relativa(desde_folder, hacia_folder, hacia_archivo):
    """Calcula el href entre dos páginas de módulo (ambas dentro de temas/<folder>/).
    Compara CARPETAS, no números de módulo — el número de módulo ya no es
    único por sí solo (cada arquitectura numera sus módulos desde 1), pero
    el nombre de carpeta sigue siendo único en todo el sitio."""
    if desde_folder == hacia_folder:
        return hacia_archivo
    return f"../{hacia_folder}/{hacia_archivo}"

def render_sidebar(activo_arq=None, activo_num=None, activo_sub=None, es_index=False):
    partes = ['<aside>\n            <h3>Índice de la guía</h3>\n            <ul class="lista-arquitecturas">']
    desde_folder = None
    if activo_arq is not None and activo_num is not None:
        for arq in ARQUITECTURAS:
            if arq["clave"] == activo_arq:
                for m in arq["modulos"]:
                    if m["num"] == activo_num:
                        desde_folder = m["folder"]

    for arq in ARQUITECTURAS:
        arq_abierta = ' class="abierto"' if arq["clave"] == activo_arq else ''
        partes.append(f'                <li{arq_abierta}>')
        partes.append('                    <a href="#" class="modulo-toggle arquitectura-toggle">')
        partes.append(f'                        {arq["nombre"]}')
        partes.append('                        <svg class="chevron" viewBox="0 0 512 512"><path fill="currentColor" d="M233.4 406.6c12.5 12.5 32.8 12.5 45.3 0l192-192c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0L256 338.7 86.6 169.4c-12.5-12.5-32.8-12.5-45.3 0s-12.5 32.8 0 45.3l192 192z"/></svg>')
        partes.append('                    </a>')
        partes.append('                    <ul class="lista-modulos">')

        for m in arq["modulos"]:
            if len(m["subitems"]) == 1:
                # Módulo de una sola página: enlace directo, sin toggle ni
                # submenú — evita repetir el mismo título dos veces
                # ("1. Introducción" seguido de "1.1 Introducción").
                (snum, slug, stitulo) = m["subitems"][0]
                clave = (arq["clave"], m["num"], snum)
                construido = clave in CONSTRUIDOS
                es_activo = (arq["clave"] == activo_arq and m["num"] == activo_num and snum == activo_sub)
                cls = ' activo' if es_activo else ''
                archivo = f"{m['num']}-{snum}-{slug}.html"
                etiqueta = f'<span class="modulo-num">{m["num"]}.</span> {m["nombre"]}'
                if not construido:
                    partes.append(f'                        <li><span class="sublink-pendiente modulo-link-directo{cls}">{etiqueta}</span></li>')
                elif es_index:
                    partes.append(f'                        <li><a href="temas/{m["folder"]}/{archivo}" class="modulo-link-directo{cls}">{etiqueta}</a></li>')
                else:
                    href = ruta_relativa(desde_folder, m["folder"], archivo)
                    partes.append(f'                        <li><a href="{href}" class="modulo-link-directo{cls}">{etiqueta}</a></li>')
                continue

            modulo_abierto = ' class="abierto"' if (arq["clave"] == activo_arq and m["num"] == activo_num) else ''
            partes.append(f'                        <li{modulo_abierto}>')
            partes.append('                            <a href="#" class="modulo-toggle">')
            partes.append(f'                                <span class="modulo-num">{m["num"]}.</span> {m["nombre"]}')
            partes.append('                                <svg class="chevron" viewBox="0 0 512 512"><path fill="currentColor" d="M233.4 406.6c12.5 12.5 32.8 12.5 45.3 0l192-192c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0L256 338.7 86.6 169.4c-12.5-12.5-32.8-12.5-45.3 0s-12.5 32.8 0 45.3l192 192z"/></svg>')
            partes.append('                            </a>')
            partes.append('                            <ul class="lista-subitems">')

            for (snum, slug, stitulo) in m["subitems"]:
                texto = f"{m['num']}.{snum} {stitulo}"
                clave = (arq["clave"], m["num"], snum)
                construido = clave in CONSTRUIDOS
                lleno = construido and bool(CONTENIDO[clave]["cuerpo"].strip())
                es_activo = (arq["clave"] == activo_arq and m["num"] == activo_num and snum == activo_sub)
                clases = []
                if es_activo: clases.append("activo")
                if lleno: clases.append("lleno")
                cls = f' class="{" ".join(clases)}"' if clases else ''
                archivo = f"{m['num']}-{snum}-{slug}.html"
                if not construido:
                    partes.append(f'                                <li{cls}><span class="sublink-pendiente">{texto}</span></li>')
                elif es_index:
                    partes.append(f'                                <li{cls}><a href="temas/{m["folder"]}/{archivo}">{texto}</a></li>')
                else:
                    href = ruta_relativa(desde_folder, m["folder"], archivo)
                    partes.append(f'                                <li{cls}><a href="{href}">{texto}</a></li>')

            partes.append('                            </ul>')
            partes.append('                        </li>')

        partes.append('                    </ul>')
        partes.append('                </li>')

    partes.append('            </ul>\n        </aside>')
    return "\n".join(partes)

def render_pagina_modulo(arq, m, snum, slug, stitulo):
    datos = CONTENIDO[(arq["clave"], m["num"], snum)]
    titulo_pagina = f"{m['num']}.{snum} {stitulo}"
    pre = PRE.replace(
        re.search(r'<title>.*?</title>', PRE).group(0),
        f'<title>Archipiélagos del saber — {titulo_pagina}</title>'
    )

    sidebar = render_sidebar(activo_arq=arq["clave"], activo_num=m["num"], activo_sub=snum)

    # Reposicionar el scroll del índice ANTES de que el navegador pinte el
    # estado inicial (scrollTop=0). Se hace con un <script> en línea, justo
    # después del <aside>, porque un script externo al final del <body>
    # (como app.js) corre demasiado tarde: el navegador ya pintó el panel
    # en su posición inicial durante varios cuadros, y el reposicionamiento
    # posterior se ve como un salto — confirmado con Playwright (el aside
    # queda en scrollTop=0 durante ~40ms antes de saltar). Al ejecutarse en
    # línea durante el parseo, este script corre antes de ese primer pintado.
    script_scroll_inicial = '''<script>
(function () {
    var panelIndice = document.currentScript.previousElementSibling;
    var activoEnIndice = panelIndice.querySelector('.lista-subitems li.activo, .modulo-link-directo.activo');
    if (activoEnIndice && activoEnIndice.offsetParent === panelIndice) {
        var centrado = activoEnIndice.offsetTop - (panelIndice.clientHeight / 2) + (activoEnIndice.offsetHeight / 2);
        panelIndice.scrollTop = Math.max(0, centrado);
    }
})();
</script>'''

    metafora_html = f' <span class="metafora">| {m["metafora"]}</span>' if m["metafora"] else ''

    cuerpo_html = datos["cuerpo"] if datos["cuerpo"].strip() else '<p class="contenido-vacio">&nbsp;</p>'

    nota_html = ''
    if datos["nota"].strip():
        nota_html = f'''
            <div class="nota">
                <strong>Nota de desarrollo</strong>
                <p>{datos["nota"]}</p>
            </div>'''

    ruta_migas = f'Inicio &gt; {arq["nombre"]} &gt; {m["nombre"]} &gt; {m["num"]}.{snum}'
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
        if (arq["clave"], m["num"], p_num) in CONSTRUIDOS:
            prev_html = f'<a href="{m["num"]}-{p_num}-{p_slug}.html">← Anterior</a>'
        else:
            prev_html = '<span class="boton-desactivado">← Anterior</span>'
    else:
        prev_html = '<span class="boton-desactivado">← Anterior</span>'

    if idx < len(subitems) - 1:
        n_num, n_slug, _ = subitems[idx+1]
        if (arq["clave"], m["num"], n_num) in CONSTRUIDOS:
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

    return pre + sidebar + script_scroll_inicial + "\n\n        " + encabezado + navegacion + POST

def escribir(path, contenido):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(contenido)

def generar_todo():
    generados = []
    for arq in ARQUITECTURAS:
        for m in arq["modulos"]:
            for (snum, slug, stitulo) in m["subitems"]:
                if (arq["clave"], m["num"], snum) not in CONSTRUIDOS:
                    continue
                html = render_pagina_modulo(arq, m, snum, slug, stitulo)
                archivo = f"{m['num']}-{snum}-{slug}.html"
                ruta = os.path.join(RAIZ, "temas", m["folder"], archivo)
                escribir(ruta, html)
                generados.append(ruta)
    return generados

def texto_plano(html):
    """Convierte HTML simple a texto plano, suficiente para indexar búsqueda
    (no necesita ser perfecto — solo evitar que las etiquetas contaminen la
    comparación de texto)."""
    import re as _re
    sin_tags = _re.sub(r'<[^>]+>', ' ', html)
    sin_tags = sin_tags.replace('&nbsp;', ' ').replace('&amp;', '&')
    return _re.sub(r'\s+', ' ', sin_tags).strip()

def generar_indice_busqueda():
    """Genera js/busqueda-indice.js: un arreglo con título, url (relativa a
    la raíz del sitio) y texto plano de cada página construida — usado por
    el buscador para encontrar coincidencias dentro del contenido, no solo
    en los títulos del índice lateral."""
    entradas = []
    for arq in ARQUITECTURAS:
        for m in arq["modulos"]:
            for (snum, slug, stitulo) in m["subitems"]:
                clave = (arq["clave"], m["num"], snum)
                if clave not in CONSTRUIDOS:
                    continue
                datos = CONTENIDO[clave]
                titulo = f"{m['num']}.{snum} {stitulo}"
                titulo_completo = f"{titulo} — {arq['nombre']} — {m['nombre']}"
                archivo = f"{m['num']}-{snum}-{slug}.html"
                url = f"temas/{m['folder']}/{archivo}"
                texto = texto_plano(datos["cuerpo"])
                entradas.append({"titulo": titulo_completo, "url": url, "texto": texto})

    entradas.append({
        "titulo": "Inicio — Archipiélagos del saber, Guía ",
        "url": "index.html",
        "texto": "portada bienvenida archipiélagos del saber índice del manual"
    })

    def escapar(s):
        return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ')

    lineas = ["const SEARCH_INDEX = ["]
    for e in entradas:
        lineas.append(
            '  { "titulo": "' + escapar(e["titulo"]) + '", '
            '"url": "' + escapar(e["url"]) + '", '
            '"texto": "' + escapar(e["texto"]) + '" },'
        )
    lineas.append("];")

    escribir(os.path.join(RAIZ, "js", "busqueda-indice.js"), "\n".join(lineas))
    return len(entradas)

def render_index():
    pre = PRE.replace(
        re.search(r'<title>.*?</title>', PRE).group(0),
        '<title>Archipiélagos del saber — Guía  </title>'

    ).replace('href="../../css/estilos.css"', 'href="css/estilos.css"')

    sidebar = render_sidebar(activo_arq=None, activo_num=None, activo_sub=None, es_index=True)

    contenido = f'''<section class="contenido">
            <div class="ruta">Inicio</div>

            <div class="modulo-encabezado">
                <h2>Archipiélagos del saber — Exploración y diálogo </h2>
            </div>

            <div class="modulo-encabezado">

            <h2>Presentación</h2></div>

{epigrafe("Es necesario aprender a navegar en un océano de incertidumbres a través de archipiélagos de certeza [Edgar Morin, 1999, p. 3]", cita_num=1)}

<p>
"Archipiélagos del saber" modela un viaje de exploración y diálogo con el saber sea como logro o producto de la condición humana. Su configuración y articulación - siempre plural - mostrará las certezas e incertidumbres propias del saber y, también, las trayectorias posibles - siempre creadas por nosotros - para un saber mejor.
</p>

<p>
Su nombre abreva de las ideas dispersas y disponibles de Édouard Glissant{cita_nota(2)}, de Sebastian Brant{cita_nota(3)}, de Michell Foucault{cita_nota(4)}, de Sygmund Bauman{cita_nota(5)}, de Robert Castel{cita_nota(6)} y otros más que aquí re-interpretamos como un viaje de exploración y diálogo con las formas de saber.
</p>

<p>

Archipiélagos del saber ofrece una curaduría{cita_nota(7)} para organizar, almacenar, recuperar y aplicar la información en actividades académicas tanto de forma lineal como relacional. Si bien esto genera ya un tipo de organización, las formas de configurar y articular el saber como una forma de elaboración propia agregan procesos creativos, éticos y políticos que el sistema no posee (emergencias){cita_nota(8)}. Más allá de los algoritmos está el gusto sobre un saber, el posicionamiento sobre un saber, el espacio y el tiempo en que se reflexiona sobre un saber, la complicidad objetiva sobre un saber{cita_nota(9)}. Esto amplifica el significado de curaduría.

</p>

<p>
Cada módulo del sistema se presenta bajo dos lógicas. Una formal - establecimiento, líneas de trabajo, proyectos, etc., y, otra, metafórica — nodos, flujos, trayectorias, etc. —. La primera mantiene la estructura y función, la segunda extiende la comprensión acerca de cómo se relaciona la información con nuestros propósitos y objetivos de trabajo. La imagen 1 muestra la estructura organizacional del sistema; mientras que la imagen 2: una de las intefaces de la aplicación.

</p>


<figure class="figura">
<img src="Img/EstOrg.jpg" width="551" height="228" alt="organización y estructura del sistema"/>
<figcaption><strong>Imagen 1: Estructura | organización del sistema</strong></figcaption>
</figure>

<figure class="figura">
<img src="Img/age_Arch.png" width="551" height="228" alt="Organización visual interfaz agenda"/>
<figcaption><strong>Imagen 2: Interfaz: agenda</strong></figcaption>
</figure>

<p> La aplicación se dirige a mujeres y hombres estudiantes y académicos involucrados en estas actividades. Su desarrollo responde a la necesidad de crear formas organizacionales de información para asistir en los procesos del trabajo académico: investigación y escritura. Esta aplicación constituye un primer acercamiento.
</p>

 <p>
 Esta guía documenta la arquitectura conceptual, técnica y operativa del sistema "Archipiélagos del saber" desarrollado con la aplicación FileMaker v19.3{cita_nota(10)}. La primera ofrece los presupuestos teóricos y metodológicos que orientaron el desarrollo de la aplicación, la segunda presenta el proceso de diseño, desarrollo e implementación y, la tercera, ofrece una guía de uso.
</P>



<p>
Usa el índice de la izquierda para navegar por la guía de uso.
</p>


{notas_al_pie([
    "Morin, E. (1999). Los 7 saberes necesarios para la educación del futuro (M. Vallejo-Gómez &amp; F. Girard, Vallejo, Nelson, Trans.). Unesco.",
    "Glissant, E. d. (2020). Treatise on the whole-world (C. Britton, Trans.). Liverpool University Press.",
    "Brant, S. (1998). La nave de los necios. Akal. (Original work published 1495)",
	"Foucault, M. (1998). Historia de la locura en la época clásica I (J. Utrilla, Trans.). Fondo de Cultura Económica. (Original work published 1964)",
    "Bauman, Z. (2008). Archipiélago de excepciones (A. S. Mosqueda, Trans.). Katz-CCCB. (Original work published 2005)",
    "Texto de la segunda nota al pie.",
    "Bhaskar, M. (2014). La máquina de contenido. Hacia una teoría de la edición desde la imprenta hasta la red digital (R. Rubio, Trans.). Fondo de Cultura Económica. (Original work published 2013.)",
    "Nos referimos a la idea de que una emergencia surge de las interacciones de un sistema, aunque no forme parte de él.",
    "Bourdieu, P. (1976/2000). Sociology in question (R. Nice, Trans.). Sage.",
	"Filemaker 19.3 https://www.claris.com/es/filemaker/",
])}


 <div class="nota">
                <strong>Nota de desarrollo</strong>
                <p>Esta guía está en construcción. Consúltela en <a href="https://leodegunther.github.io/Archipielagos/index.html"> Archipiélagos del saber</a></p>
            </div>

        </section>'''

    post = POST.replace('src="../../js/app.js"', 'src="js/app.js"') \
               .replace('src="../../js/busqueda-indice.js"', 'src="js/busqueda-indice.js"') \
               .replace('window.PROFUNDIDAD_SITIO = "../../";', 'window.PROFUNDIDAD_SITIO = "";')

    return pre + sidebar + "\n\n        " + contenido + post

if __name__ == "__main__":
    archivos = generar_todo()
    print(f"Generados {len(archivos)} archivos de módulos:")
    for a in archivos:
        print(" -", a.replace(RAIZ + "/", ""))

    escribir(os.path.join(RAIZ, "index.html"), render_index())
    print("Generado index.html")

    total_indice = generar_indice_busqueda()
    print(f"Generado js/busqueda-indice.js con {total_indice} páginas indexadas")
