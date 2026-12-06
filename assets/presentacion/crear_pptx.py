"""Builds the ClimeGreen PowerPoint deck with python-pptx."""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).parent
OUT = HERE / "ClimeGreen-Arquitectura.pptx"

# Palette: deep navy surface, bone paper, one gold accent (same as the HTML deck).
NAVY, NAVY_SOFT, GOLD = "1C2644", "232F55", "C8A870"
PAPER, PAPER_SOFT, INK, INK_MUTED = "F0ECE3", "E6E0D4", "1C2644", "5B6480"
TITLE_FONT, BODY_FONT, MONO_FONT = "Georgia", "Segoe UI", "Consolas"

W, H, M = 13.333, 7.5, 0.7
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(int(W * 914400)), Emu(int(H * 914400))
BLANK = prs.slide_layouts[6]


def text(slide, x, y, w, h, runs, size, color, font=BODY_FONT, bold=False, italic=False,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=0, line_spacing=None):
    """runs: a string, or a list of paragraphs made of (text, {overrides}) items."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(frame, side, 0)
    paragraphs = runs if isinstance(runs, list) else [[(runs, {})]]
    for i, items in enumerate(paragraphs):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        if line_spacing:
            p.line_spacing = line_spacing
        for content, opts in items:
            r = p.add_run()
            r.text = content
            r.font.name = opts.get("font", font)
            r.font.size = Pt(opts.get("size", size))
            r.font.bold = opts.get("bold", bold)
            r.font.italic = opts.get("italic", italic)
            r.font.color.rgb = RGBColor.from_string(opts.get("color", color))
    return box


def slide(bg):
    s = prs.slides.add_slide(BLANK)
    fill = s.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor.from_string(bg)
    return s


def notes(s, body):
    s.notes_slide.notes_text_frame.text = body


def foot(s, label, page, dark):
    color = "A9B2CC" if dark else INK_MUTED
    text(s, M, H - 0.55, 8, 0.3, label, 12, color)
    text(s, W - M - 1.5, H - 0.55, 1.5, 0.3, f"{page:02d} / 11", 12, color, align=PP_ALIGN.RIGHT)


def section(number, title_plain, title_em, lead, page):
    s = slide(NAVY)
    text(s, M, 1.7, 8, 0.4, number, 13, GOLD)
    text(s, M, 2.3, 9.2, 2.4, [[(title_plain, {}), (title_em, {"italic": True, "color": GOLD})]],
         50, PAPER, TITLE_FONT, line_spacing=1.0)
    text(s, M, 5.0, 6.5, 1.0, lead, 20, "A9B2CC")
    foot(s, "ClimeGreen", page, True)
    return s


# 1 · Cover
s = slide(NAVY)
text(s, M, 1.4, 10, 0.4, "PROYECTO DE EQUIPO  ·  5 PERSONAS  ·  DICIEMBRE 2026", 13, "A9B2CC")
text(s, M, 2.0, 11.5, 2.6, [[("ClimeGreen", {})], [("Arquitectura y despliegue", {"italic": True, "color": GOLD})]],
     60, PAPER, TITLE_FONT, bold=True, line_spacing=1.0)
text(s, M, 5.0, 8.5, 1.0,
     "Cómo se construye el sistema, cómo se publica su interfaz web en Appwrite y cómo llegan los cambios de Git a producción.",
     20, "C9CFE0")
text(s, M, H - 0.7, 5, 0.4, "J. Sebastian Gómez S.", 14, "A9B2CC")
text(s, W - M - 5, H - 0.7, 5, 0.4, "climegreen.luxsovereign.tech", 14, "A9B2CC", align=PP_ALIGN.RIGHT)
notes(s, "Presento ClimeGreen: qué hace el sistema, cómo está repartido el código en el equipo y cómo lo "
         "publicamos en la nube. Al final enseño la aplicación funcionando en su URL.")

# 2 · Section 1
s = section("01  ·  EL SISTEMA", "Un sistema para ", "medir", "Qué problema resuelve ClimeGreen y de qué piezas se compone.", 2)
notes(s, "Primero el contexto: qué es el sistema y de qué módulos se compone.")

# 3 · Statement
s = slide(NAVY)
text(s, M, 0.7, 8, 0.4, "MONITORIZACIÓN CLIMÁTICA URBANA", 13, GOLD)
text(s, M, 1.5, 11.5, 4.6, [[("Los técnicos registran mediciones y el sistema las ", {}),
                             ("valida, guarda y evalúa", {"italic": True, "color": GOLD}),
                             (" contra umbrales de alerta.", {})]], 40, PAPER, TITLE_FONT, line_spacing=1.1)
foot(s, "ClimeGreen", 3, True)
notes(s, "Un técnico introduce fecha, zona, temperatura, humedad, viento y lluvia. El sistema rechaza datos "
         "fuera de rango, impide duplicados por fecha y zona, guarda el registro y avisa cuando se superan "
         "los umbrales de alerta amarilla o roja.")

# 4 · Modules (row list)
s = slide(PAPER)
text(s, M, 0.6, 11, 0.4, "CÓDIGO  ·  MÓDULOS", 13, INK_MUTED)
text(s, M, 1.2, 11, 1.0, [[("Módulos base y ", {}), ("la interfaz web", {"italic": True, "color": "8A6E2F"})]],
     40, INK, TITLE_FONT)
rows = [("validations.py", "Fechas, texto y rangos numéricos"),
        ("storage.py", "Persistencia en JSON, filtros y duplicados"),
        ("alerts.py", "Umbrales de alerta y registro de eventos"),
        ("cli.py, gui.py y tests/", "Interfaces de consola y escritorio, y pruebas"),
        ("web.py y despliegue", "Interfaz web, Appwrite y dominio")]
y = 2.5
for i, (name, desc) in enumerate(rows):
    last = i == len(rows) - 1
    text(s, M, y + 0.22, 4.6, 0.5, name, 24, NAVY if not last else "8A6E2F", MONO_FONT, bold=True)
    text(s, M + 4.9, y + 0.26, 7.0, 0.5, desc, 20, INK)
    if not last:
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M), Inches(y + 0.86), Inches(W - 2 * M), Pt(0.75))
        bar.fill.solid(); bar.fill.fore_color.rgb = RGBColor.from_string("CAC4B4"); bar.line.fill.background()
    y += 0.9
foot(s, "src/climegreen/", 4, False)
notes(s, "El reparto está pensado para que cada persona pueda explicar su parte. Yo me encargo de la "
         "interfaz web y de todo lo relacionado con el despliegue.")

# 5 · Section 2
s = section("02  ·  PUBLICACIÓN", "De la consola al ", "navegador",
            "La interfaz web se publica en Appwrite, con las mediciones en una tabla.", 5)
notes(s, "Ahora la parte central: cómo publicamos la aplicación para que cualquiera la abra en un navegador.")

# 6 · Compare (two columns)
s = slide(NAVY)
text(s, M, 0.6, 8, 0.4, "EN LOCAL  ·  EN LA NUBE", 13, "A9B2CC")
text(s, M, 1.2, 11, 0.8, "Dos formas de guardar una medición", 36, PAPER, TITLE_FONT)
cols = [(M, "EN LOCAL", "Un archivo JSON", PAPER,
         "La app de escritorio y la interfaz web guardan cada medición en datos.json.",
         ["Funciona sin conexión ni cuenta", "El sistema de archivos se puede escribir"]),
        (M + 6.2, "EN APPWRITE", "Una tabla de TablesDB", GOLD,
         "Una Function tiene el sistema de archivos en solo lectura, así que las mediciones van a la tabla mediciones.",
         ["Los datos sobreviven a cada despliegue", "Clave de API propia para cada ejecución"])]
for x, kicker, head, head_color, lead, bullets in cols:
    text(s, x, 2.5, 5.6, 0.35, kicker, 13, GOLD if head_color == GOLD else "A9B2CC")
    text(s, x, 2.95, 5.6, 0.7, head, 28, head_color, TITLE_FONT)
    text(s, x, 3.8, 5.6, 1.2, lead, 18, "C9CFE0")
    text(s, x, 5.1, 5.6, 1.4, [[(b, {})] for b in bullets], 18, PAPER, space_after=10)
line = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(M + 5.95), Inches(2.5), Pt(0.75), Inches(4.0))
line.fill.solid(); line.fill.fore_color.rgb = RGBColor.from_string("3A4A70"); line.line.fill.background()
foot(s, "ClimeGreen", 6, True)
notes(s, "Aquí está el problema técnico más importante. En local, guardar en un JSON funciona. En Appwrite "
         "no, porque la Function no puede escribir archivos. La solución es guardar en una tabla, usando una "
         "clave de API que Appwrite genera y cambia en cada ejecución.")

# 7 · Files (text + outline box)
s = slide(PAPER)
text(s, M, 0.6, 8, 0.4, "DISEÑO  ·  DECISIONES", 13, INK_MUTED)
text(s, M, 1.2, 5.8, 1.6, [[("Sin tocar el código de los ", {}), ("demás", {"italic": True, "color": "8A6E2F"})]],
     36, INK, TITLE_FONT, line_spacing=1.05)
text(s, M, 3.0, 5.6, 0.9, "El despliegue vive en archivos propios; los módulos del equipo no cambian.", 18, INK_MUTED)
items = [("appwrite.py", "traduce cada petición HTTP a la app Flask"),
         ("appwrite_storage.py", "las mismas funciones que storage.py, sobre la tabla"),
         ("appwrite.json", "guarda la configuración de la Function")]
text(s, M, 4.1, 5.8, 2.4, [[(n + " ", {"bold": True, "color": NAVY, "font": MONO_FONT}), (d, {})] for n, d in items],
     18, INK, space_after=14)
box = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.1), Inches(2.0), Inches(5.5), Inches(3.5))
box.fill.solid(); box.fill.fore_color.rgb = RGBColor.from_string(PAPER_SOFT)
box.line.color.rgb = RGBColor.from_string("CAC4B4"); box.line.width = Pt(0.75)
tree = [("src/climegreen/", NAVY), ("├── web.py", INK_MUTED), ("├── storage.py", INK_MUTED),
        ("├── appwrite.py", "8A6E2F"), ("└── appwrite_storage.py", "8A6E2F")]
text(s, 7.5, 2.45, 4.8, 2.8, [[(a, {"color": c, "bold": a.endswith("/")})] for a, c in tree], 20, INK, MONO_FONT, line_spacing=1.5)
foot(s, "En local, sin las variables de Appwrite, la app sigue usando el JSON", 7, False)
notes(s, "Como cada compañero explica su módulo, no modificamos su código. Añadimos archivos nuevos que se "
         "conectan con los existentes. En local, sin las variables de entorno de Appwrite, la aplicación "
         "sigue usando el JSON como siempre.")

# 8 · Diagram
s = slide(NAVY)
text(s, M, 0.5, 11, 0.7, [[("Del navegador a la tabla en ", {}), ("tres saltos", {"italic": True, "color": GOLD})]],
     34, PAPER, TITLE_FONT)
img_w, img_h = 11.4, 11.4 * 530 / 1000
s.shapes.add_picture(str(HERE / "arquitectura-dark.png"), Inches((W - img_w) / 2), Inches(1.45),
                     Inches(img_w), Inches(img_h))
foot(s, "Hecho con stack-diagram", 8, True)
notes(s, "Leo el diagrama de izquierda a derecha. El técnico abre el dominio; Cloudflare resuelve el nombre "
         "y lo envía a Appwrite; allí la Function ejecuta la app Flask y guarda las mediciones en la tabla. "
         "Abajo, en punteado, está el desarrollo: el repositorio en GitHub y el entorno local con Python y pytest.")

# 9 · Process (numbered steps)
s = slide(PAPER)
text(s, M, 0.6, 8, 0.4, "GIT  ·  FLUJO DE TRABAJO", 13, INK_MUTED)
text(s, M, 1.2, 11, 0.8, [[("Del PR a producción, ", {}), ("paso a paso", {"italic": True, "color": "8A6E2F"})]],
     36, INK, TITLE_FONT)
steps = [("01", "Rama de trabajo", "Cada persona desarrolla en feature/*."),
         ("02", "features", "Pull request con revisión de otra persona del equipo."),
         ("03", "develop", "Se integra lo que ya está probado en conjunto."),
         ("04", "Despliegue", "Appwrite compila el commit y lo deja activo.")]
gap, step_w = 0.55, (W - 2 * M - 3 * 0.55) / 4
for i, (num, head, desc) in enumerate(steps):
    x = M + i * (step_w + gap)
    text(s, x, 2.6, step_w - 0.7, 1.3, num, 66, GOLD, TITLE_FONT, italic=True)
    text(s, x, 4.05, step_w, 0.6, head, 24, INK, TITLE_FONT, bold=True)
    text(s, x, 4.75, step_w, 1.3, desc, 16, INK_MUTED)
    if i < 3:
        text(s, x + step_w, 2.95, 0.55, 0.6, "→", 28, "A9B2CC", align=PP_ALIGN.CENTER)
foot(s, "Rulesets de GitHub activos: sin revisión no se puede fusionar", 9, False)
notes(s, "Trabajamos con ramas: una rama por persona, que se fusiona en features mediante un pull request "
         "con revisión, y de ahí a develop. El repositorio tiene reglas que impiden fusionar sin esa "
         "revisión. El despliegue en Appwrite se hace a partir de lo que hay en features.")

# 10 · Stats
s = slide(NAVY)
text(s, M, 0.6, 8, 0.4, "RESULTADOS", 13, "A9B2CC")
text(s, M, 1.2, 11, 0.8, [[("Qué hay ", {}), ("funcionando", {"italic": True, "color": GOLD}), (" hoy", {})]],
     36, PAPER, TITLE_FONT)
stats = [("1.825", "Mediciones del año 2025 cargadas en la tabla, cinco zonas de Madrid", "Probado en Appwrite"),
         ("42", "Pruebas automáticas con pytest, del sistema, el adaptador y el almacenamiento", "pytest"),
         ("0", "Líneas cambiadas en validaciones, almacenamiento y alertas", "Comparado con features")]
col_w = (W - 2 * M) / 3
for i, (value, label, source) in enumerate(stats):
    x = M + i * col_w
    text(s, x, 2.4, col_w - 0.5, 1.7, value, 80, GOLD, TITLE_FONT, bold=True)
    text(s, x, 4.25, col_w - 0.5, 1.15, label, 18, PAPER)
    text(s, x, 5.6, col_w - 0.5, 0.4, source, 12, "A9B2CC")
foot(s, "6 de diciembre de 2026", 10, True)
notes(s, "El estado actual: la tabla tiene los 1.825 registros del dataset, la suite de pruebas pasa al "
         "completo y ningún módulo de los compañeros se ha modificado.")

# 11 · Closing
s = slide(NAVY)
text(s, M, 1.7, 8, 0.4, "CLIMEGREEN", 13, GOLD)
text(s, M, 2.3, 10, 1.8, [[("La aplicación ya está ", {}), ("en línea", {"italic": True, "color": GOLD})]],
     54, PAPER, TITLE_FONT, bold=True)
text(s, M, 4.4, 10, 0.6, "climegreen.luxsovereign.tech", 26, "C9CFE0")
text(s, M, 5.4, 10.5, 0.8,
     "Pendiente: el pull request de features a develop espera la revisión de un compañero.", 18, "A9B2CC")
foot(s, "J. Sebastian Gómez S.", 11, True)
notes(s, "Cierro enseñando la aplicación en directo: el formulario, la tabla de mediciones y la exportación "
         "a CSV. Menciono lo que queda por hacer.")

prs.core_properties.title = "ClimeGreen · Arquitectura y despliegue"
prs.core_properties.author = "J. Sebastian Gómez S."
prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
