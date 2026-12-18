"""Genera la portada (index.html) en ES/EN. El portfolio es lo principal; debajo, experiencia, herramientas, formación y contacto.
Uso: python3 tools/build_home.py
"""
import os, html, hashlib

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
e = html.escape

def V(rel):
    return rel + '?v=' + hashlib.md5(open(os.path.join(ROOT, rel), 'rb').read()).hexdigest()[:8]

def L(es, en, tag='span', cls=''):
    c = f' {cls}' if cls else ''
    return f'<{tag} class="l-es{c}">{es}</{tag}><{tag} class="l-en{c}">{en}</{tag}>'

# ---------- Proyectos destacados (enlazan al portfolio) ----------
FEATURED = [
    ('estribo-3d', 'estribo', 'Estribos de aluminio mecanizado', 'Machined aluminium footpegs', 'Diseño, fatiga y CNC · 3D interactivo', 'Design, fatigue and CNC · interactive 3D'),
    ('motor-ktm', 'motor-ktm', 'Motor de competición KTM', 'KTM racing engine', 'Reparación, diagnóstico y mantenimiento', 'Repair, diagnosis and maintenance'),
    ('cam', 'cam', 'Del CAD al CNC', 'From CAD to CNC', 'CAM en Fusion 360 y código Fagor', 'Fusion 360 CAM and Fagor code'),
    ('rodadas', 'rodadas', 'Rodadas y pruebas en pista', 'Track days and testing', 'UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
    ('coche-rc', 'coche-rc', 'Coche RC de UPM Racing', 'UPM Racing RC car', 'Juntas cardan, FEA y electrónica', 'Universal joints, FEA and electronics'),
    ('kart', 'kart', 'Restauración de un kart', 'Kart restoration', 'Taller, soldadura y CAD', 'Workshop, welding and CAD'),
    ('fotoelasticidad', 'fotoelasticidad', 'Fotoelasticidad', 'Photoelasticity', 'Concentración de tensiones a la vista', 'Stress concentration you can see'),
]

EXPERIENCE = [
    dict(when=('oct 2025 – actualidad', 'Oct 2025 – present'),
         title=('Desarrollo de powertrain · Sistemas de admisión', 'Powertrain development · Intake systems'),
         org=('UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
         es=['Adaptación de un motor KTM 250 SX-F de motocross a un prototipo de competición en circuito, desde el concepto y el CAD hasta la fabricación y las pruebas.',
             ['Sistema de admisión: conducto ram air con difusor integrado en la caja de aire, volumen de la caja y comportamiento Helmholtz, y trompetas de longitud variable para mejorar el rendimiento volumétrico en todo el rango de régimen.',
              'Diseño en 3DEXPERIENCE, CFD en STAR-CCM+ y simulación 1D de dinámica de gases.',
              'Herramientas propias en Python y MATLAB para predecir parámetros del mapa motor.',
              'Diseño de piezas de aluminio mecanizado, como los <a href="portfolio/#estribo-3d">estribos</a> dimensionados a flexión y a impacto.',
              'Apoyo en la fabricación del escape y coordinación de interfaces con el resto del equipo.']],
         en=['Adapting a KTM 250 SX-F motocross engine into a circuit racing prototype, from concept and CAD to manufacturing and testing.',
             ['Intake system: ram air inlet with a diffuser blended into the airbox, airbox volume and Helmholtz behaviour, and variable length trumpets to raise volumetric efficiency across the rev range.',
              'Design in 3DEXPERIENCE, CFD in STAR-CCM+ and 1D gas dynamics simulation.',
              'My own Python and MATLAB tools to predict engine map parameters.',
              'Machined aluminium parts, such as the <a href="portfolio/#estribo-3d">footpegs</a> sized for bending and crash loads.',
              'Support in manufacturing the exhaust and coordination of interfaces with the rest of the team.']]),
    dict(when=('feb 2025 – actualidad', 'Feb 2025 – present'),
         title=('Comisario de pista con licencia FIA', 'FIA licensed track marshal'),
         org=('Circuito de Madrid Jarama – RACE', 'Circuito de Madrid Jarama – RACE'),
         es=[['Banderas, intervención en incidentes (accidentes, salidas de pista e incendios) y control del pit lane.',
              'Apoyo a dirección de carrera: conteo de vueltas, entrada a boxes y sanciones.',
              'Comisario en el Gran Premio de Fórmula 1 en el MADRING (F1, F2 y F3).']],
         en=[['Flag marshalling, incident intervention (crashes, run offs and fires) and pit lane control.',
              'Race control support: lap counting, pit entry and penalties.',
              'Marshal at the Formula 1 Grand Prix at MADRING (F1, F2 and F3).']]),
    dict(when=('oct 2024 – ago 2025', 'Oct 2024 – Aug 2025'),
         title=('Formula Student Academy', 'Formula Student Academy'),
         org=('UPM Racing', 'UPM Racing'),
         es=[['Diseño en CAD y validación por elementos finitos de la suspensión.',
              'Transmisión trasera con junta cardan para llevar el par al eje con desalineación angular.',
              'Integración de la electrónica de control con microcontroladores.',
              'Impresión 3D, fabricación, montaje y pruebas; defensa del diseño ante ingenieros de la industria.']],
         en=[['CAD design and finite element validation of the suspension.',
              'Rear drivetrain with a universal joint carrying torque to the axle under angular misalignment.',
              'Integration of the microcontroller based control electronics.',
              '3D printing, manufacturing, assembly and testing; design defended in front of engineers from industry.']]),
]

TOOLS = [
    ('motores-termicos/comparativa-mep-mec-hcci/', 'Simulador · Termodinámica', 'Simulator · Thermodynamics', 'MEP, MEC y HCCI', 'SI, CI and HCCI',
     'Modelo 0D de ciclo cerrado que compara gasolina, diésel y autoignición homogénea.', 'Closed cycle 0D model comparing petrol, diesel and homogeneous autoignition.'),
    ('diseno-mecanico/junta-cardan/', 'Simulador · Cinemática', 'Simulator · Kinematics', 'Doble junta cardan', 'Double universal joint',
     'Fluctuación de velocidad en montajes Z, W y espaciales.', 'Speed fluctuation in Z, W and spatial layouts.'),
    ('diseno-mecanico/calculo-ejes/', 'Calculadora · Fatiga', 'Calculator · Fatigue', 'Ultimate Shaft Solver', 'Ultimate Shaft Solver',
     'Fatiga de ejes y tornillos (Norton y Shigley): Goodman, ASME, vida y optimización.', 'Fatigue of shafts and bolts (Norton and Shigley): Goodman, ASME, life and optimisation.'),
    ('https://github.com/MaikelGTH/motor0d', 'Código abierto', 'Open source', 'motor0d', 'motor0d',
     'El modelo de motores en Python y MATLAB, con tests e informe.', 'The engine model in Python and MATLAB, with tests and a report.'),
]

COURSES = [
    ('nov 2026', 'Nov 2026', 'Structural Vibrations and Vibration Control Devices', 'École des Ponts ParisTech · programa ATHENS', 'École des Ponts ParisTech · ATHENS programme'),
    ('nov 2026', 'Nov 2026', 'Reto Ingenio: PRL en tuneladoras', 'Acciona e IRSST · ETSIDI, equipo de 3', 'Acciona and IRSST · ETSIDI, team of 3'),
    ('mar 2026', 'Mar 2026', 'Flow Phenomena in Turbomachinery Blade Channels', 'TU Wien · programa ATHENS · calificación A', 'TU Wien · ATHENS programme · grade A'),
    ('sep 2026', 'Sep 2026', 'Trabajo en equipo', 'Centro de Liderazgo y Tecnología UPM', 'UPM Leadership and Technology Centre'),
    ('2024 – 2025', '2024 – 2025', 'Technical knowledge in motorsport (básico y avanzado)', 'Lebalap Racing Performance', 'Lebalap Racing Performance'),
    ('jul 2024', 'Jul 2024', 'Mecánica básica de motocicletas', 'EMA Competición', 'EMA Competición'),
]

def body(items):
    out = []
    for it in items:
        out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul>' if isinstance(it, list) else f'<p>{it}</p>')
    return ''.join(out)

def featured():
    cards = []
    for k, (anchor, bg, t_es, t_en, s_es, s_en) in enumerate(FEATURED):
        cards.append(f'''<a class="fcard" href="portfolio/#{anchor}">
  <video class="clip" data-src="portfolio/video/bg-{bg}.mp4" poster="portfolio/video/bg-{bg}.jpg" muted loop playsinline disablepictureinpicture preload="none" tabindex="-1" aria-hidden="true"></video>
  <span class="num">{k+1:02d}</span>
  <span class="meta"><span class="t">{L(t_es, t_en)}</span><span class="s">{L(s_es, s_en)}</span></span>
</a>''')
    cards.append(f'<a class="fcard more" href="portfolio/"><span class="meta"><span class="t">{L("Ver los 12 proyectos", "See all 12 projects")}</span><span class="arrow">→</span></span></a>')
    return ''.join(cards)

def experience():
    out = []
    for x in EXPERIENCE:
        out.append(f'''<li class="reveal">
  <span class="when">{L(*x['when'])}</span>
  <h3>{L(*x['title'])}</h3>
  <p class="org">{L(*x['org'])}</p>
  <div class="l-es">{body(x['es'])}</div><div class="l-en">{body(x['en'])}</div>
</li>''')
    return ''.join(out)

def tools():
    return ''.join(f'''<a class="tcard reveal" href="{href}"><span class="tag">{L(tg_es, tg_en)}</span><h3>{L(t_es, t_en)}</h3><p>{L(d_es, d_en)}</p><span class="go">→</span></a>'''
                   for href, tg_es, tg_en, t_es, t_en, d_es, d_en in TOOLS)

def courses():
    return ''.join(f'<li class="reveal"><span class="when">{L(w_es, w_en)}</span><strong>{t}</strong><span class="org">{L(o_es, o_en)}</span></li>'
                   for w_es, w_en, t, o_es, o_en in COURSES)

STATEMENT = ('Desarrollo motores de competición. Me gusta llevar cada pieza de la simulación al taller y del taller a la pista.',
             'I develop racing engines. I like taking each part from simulation to the workshop and from the workshop to the track.')
def words(t):
    return ' '.join(f'<span class="w">{x}</span>' for x in e(t).split())

page = f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Miguel Ángel Serrano García · Ingeniería Mecánica</title>
  <meta name="description" content="Miguel Ángel Serrano García, estudiante de Ingeniería Mecánica en la UPM. Portfolio de proyectos: motores de competición, admisión, CAD, CFD, fabricación y pista. Busca prácticas desde febrero de 2027.">
  <link rel="canonical" href="https://miguelangelserranogarcia.com/">
  <meta property="og:title" content="Miguel Ángel Serrano García · Ingeniería Mecánica">
  <meta property="og:description" content="Portfolio: motores de competición, admisión, CAD, CFD, fabricación y pista.">
  <meta property="og:url" content="https://miguelangelserranogarcia.com/">
  <meta property="og:type" content="profile">
  <meta property="og:image" content="https://miguelangelserranogarcia.com/portfolio/img/estribo-mecanizado.jpg">
  <link rel="stylesheet" href="{V('assets/style.css')}">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&display=swap">
  <link rel="stylesheet" href="{V('assets/home.css')}">
  <script src="{V('assets/theme.js')}"></script>
  <script src="{V('assets/lang.js')}"></script>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Miguel Ángel Serrano García",
    "email": "mailto:contacto@miguelangelserranogarcia.com",
    "url": "https://miguelangelserranogarcia.com/",
    "jobTitle": "Estudiante de Ingeniería Mecánica",
    "alumniOf": {{ "@type": "CollegeOrUniversity", "name": "Universidad Politécnica de Madrid" }},
    "address": {{ "@type": "PostalAddress", "addressLocality": "Madrid", "addressCountry": "ES" }},
    "knowsAbout": ["Motores de combustión interna", "Sistemas de admisión", "CFD", "Simulación 1D de motores", "Fabricación", "CAD", "CAM"],
    "sameAs": ["https://www.linkedin.com/in/miguelangelserranogarcia", "https://github.com/MaikelGTH"]
  }}
  </script>
</head>
<body class="home">
  <header class="site">
    <div class="wrap">
      <a class="brand" href="./">Miguel Ángel Serrano García</a>
      <nav>
        <a href="portfolio/">Portfolio</a>
        <a href="#experiencia">{L('Experiencia', 'Experience')}</a>
        <a href="#herramientas">{L('Herramientas', 'Tools')}</a>
        <a href="#contacto">{L('Contacto', 'Contact')}</a>
      </nav>
    </div>
  </header>

  <section class="hero" aria-label="Inicio">
    <div class="hero-bg" aria-hidden="true"><video class="clip" src="assets/hero.mp4" poster="assets/hero.jpg" muted autoplay loop playsinline preload="metadata" disablepictureinpicture></video></div>
    <div class="hero-word" aria-hidden="true"><span>MIGUEL ÁNGEL</span><span>SERRANO GARCÍA</span></div>
    <canvas class="peg" data-model="portfolio/model/estribo.glb" aria-hidden="true"></canvas>
    <div class="dims" aria-hidden="true">
      <span class="dim d1"><b>Ø 21</b></span>
      <span class="dim d2"><b>88</b> mm</span>
      <span class="dim d3">6082-T6</span>
      <span class="dim d4"><b>−60 %</b> {L('peso', 'weight')}</span>
    </div>
    <p class="fig">FIG. 01 · {L('ESTRIBO', 'FOOTPEG')} · UPM MOTOSTUDENT PETROL · {L('MUEVE EL RATÓN', 'MOVE THE MOUSE')}</p>
    <div class="hero-in">
      <div>
        <p class="eyebrow">{L('Ingeniería Mecánica · UPM · Motores y vibraciones', 'Mechanical Engineering · UPM · Engines and vibrations')}</p>
        <p class="lead">{L('Motores de competición, del CFD al taller y a la pista.', 'Racing engines, from CFD to the workshop and the track.')}</p>
        <p class="status"><i></i>{L('Busco prácticas desde febrero de 2027 · Madrid', 'Looking for an internship from February 2027 · Madrid')}</p>
      </div>
      <div class="cta">
        <a class="big" href="portfolio/">{L('Ver portfolio', 'View portfolio')} <span>→</span></a>
        <a class="small" href="#experiencia">{L('Experiencia', 'Experience')}</a>
        <a class="small" href="#herramientas">{L('Herramientas', 'Tools')}</a>
        <a class="small" href="#contacto">{L('Contacto', 'Contact')}</a>
      </div>
    </div>
  </section>

  <section class="statement"><p class="words l-es">{words(STATEMENT[0])}</p><p class="words l-en">{words(STATEMENT[1])}</p></section>

  <section class="hscroll" id="portfolio" aria-label="Portfolio">
    <div class="sticky">
      <div class="hs-head"><span class="kicker">Portfolio</span><h2>{L('Proyectos destacados', 'Featured projects')}</h2><a href="portfolio/">{L('Todos los proyectos →', 'All projects →')}</a></div>
      <div class="track">{featured()}</div>
      <div class="bar"><i></i></div>
    </div>
  </section>

  <section class="stats bp">
    <div><b data-count="12">0</b><span>{L('proyectos en el portfolio', 'projects in the portfolio')}</span></div>
    <div><b><em>−</em><i data-count="60">0</i><em>%</em></b><span>{L('de peso en el estribo frente al comercial', 'footpeg weight against the commercial one')}</span></div>
    <div><b data-count="2">0</b><span>{L('equipos de competición', 'racing teams')}</span></div>
    <div><b>C1</b><span>{L('inglés · IELTS 7.0', 'English · IELTS 7.0')}</span></div>
  </section>

  <main>
    <section class="block" id="experiencia">
      <div class="sec-head reveal"><span class="kicker">01</span><h2>{L('Experiencia', 'Experience')}</h2></div>
      <ul class="tl">{experience()}</ul>
    </section>

    <section class="block bp bpwrap" id="herramientas">
      <span class="bp-label">{L("LÁMINA 02 · HERRAMIENTAS", "SHEET 02 · TOOLS")}</span>
      <div class="sec-head reveal"><span class="kicker">02</span><h2>{L('Herramientas y simuladores', 'Tools and simulators')}</h2></div>
      <p class="intro reveal">{L('Programas que he escrito para entender mejor lo que diseño. Se usan desde el navegador.', 'Programs I wrote to understand what I design. They run in the browser.')}</p>
      <div class="tgrid">{tools()}</div>
    </section>

    <section class="block" id="formacion">
      <div class="sec-head reveal"><span class="kicker">03</span><h2>{L('Formación y cursos', 'Education and courses')}</h2></div>
      <div class="edu reveal">
        <h3>{L('Grado en Ingeniería Mecánica', 'BSc Mechanical Engineering')}</h3>
        <p>Universidad Politécnica de Madrid · 2023 – 2027</p>
        <p class="note">{L('Especialidad en motores y vibraciones: diseño mecánico, análisis estructural, termodinámica, mecánica de fluidos y dinámica de máquinas.', 'Specialising in engines and vibrations: mechanical design, structural analysis, thermodynamics, fluid mechanics and machine dynamics.')}</p>
      </div>
      <ul class="courses">{courses()}</ul>
    </section>

    <section class="block" id="representacion">
      <div class="sec-head reveal"><span class="kicker">04</span><h2>{L('Representación universitaria', 'University representation')}</h2></div>
      <ul class="courses">
        <li class="reveal"><span class="when">{L('2023 – actualidad', '2023 – present')}</span><strong>{L('Delegado de clase y de titulación', 'Class and degree representative')}</strong><span class="org">{L('Grado en Ingeniería Mecánica · UPM', 'Mechanical Engineering degree · UPM')}</span></li>
        <li class="reveal"><span class="when">2025 – 2026</span><strong>{L('Consejo de Departamento', 'Department Council')}</strong><span class="org">{L('Ingeniería Mecánica, Química y Diseño Industrial · UPM', 'Mechanical, Chemical and Industrial Design Engineering · UPM')}</span></li>
        <li class="reveal"><span class="when">{L('marzo 2026', 'March 2026')}</span><strong>{L('Representante de la UPM en la feria AULA', 'UPM representative at the AULA fair')}</strong><span class="org">{L('IFEMA · seleccionado por el Rectorado', 'IFEMA · selected by the Rectorate')}</span></li>
      </ul>
    </section>

    <section class="block" id="competencias">
      <div class="sec-head reveal"><span class="kicker">05</span><h2>{L('Competencias', 'Skills')}</h2></div>
      <div class="skills reveal">
        <div><h3>{L('Diseño y cálculo', 'Design and analysis')}</h3><p>3DEXPERIENCE · Fusion 360 · Inventor · AutoCAD · Ansys · STAR-CCM+ · {L('simulación 1D de motores', '1D engine simulation')}</p></div>
        <div><h3>{L('Programación', 'Programming')}</h3><p>Python · MATLAB · JavaScript · {L('código G (Fagor)', 'G code (Fagor)')} · Arduino</p></div>
        <div><h3>{L('Fabricación', 'Manufacturing')}</h3><p>{L('CAM y CNC · soldadura MIG · impresión 3D · fibra de carbono · taller', 'CAM and CNC · MIG welding · 3D printing · carbon fibre · workshop')}</p></div>
        <div><h3>{L('Idiomas', 'Languages')}</h3><p>{L('Español nativo · Inglés C1 (IELTS Academic 7.0)', 'Spanish native · English C1 (IELTS Academic 7.0)')}</p></div>
      </div>
    </section>

    <section class="contact" id="contacto">
      <p class="kicker">{L('Contacto', 'Contact')}</p>
      <h2><a href="mailto:contacto@miguelangelserranogarcia.com">contacto@miguelangelserranogarcia.com</a></h2>
      <div class="cta">
        <a class="big" href="https://www.linkedin.com/in/miguelangelserranogarcia" rel="me">LinkedIn <span>→</span></a>
        <a class="small" href="https://github.com/MaikelGTH" rel="me">GitHub</a>
        <a class="small" href="portfolio/">Portfolio</a>
      </div>
    </section>
  </main>

  <footer class="site"><div class="wrap">© 2026 Miguel Ángel Serrano García · Madrid</div></footer>
  <script src="{V('assets/home.js')}"></script>
  <script type="importmap">{{"imports":{{"three":"./portfolio/vendor/three/three.module.js","three/addons/":"./portfolio/vendor/three/addons/"}}}}</script>
  <script type="module" src="{V('assets/peg3d.js')}"></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w').write(page)
print('ok', len(page))
