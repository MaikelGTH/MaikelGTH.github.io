"""Genera portfolio/index.html (ES/EN) a partir de los datos de abajo.
Uso: python3 tools/build_portfolio.py
Vídeos de fondo: python3 tools/montage.py
"""
import os, subprocess, html

ROOT = os.path.join(os.path.dirname(__file__), '..')
P = os.path.join(ROOT, 'portfolio')

def dims(name):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries',
                                   'stream=width,height', '-of', 'csv=p=0', os.path.join(P, 'video', name + '.mp4')]).decode().split(',')
    return int(out[0]), int(out[1])

# Cada proyecto: textos en ES y EN, chips, y media en orden.
# media: ('i', archivo, pie_es, pie_en) imagen; ('v', nombre, pie_es, pie_en) vídeo
PROJECTS = [
 dict(id='coche-rc', when=('oct 2024 – ago 2025', 'Oct 2024 – Aug 2025'),
  title=('Coche RC de UPM Racing', 'UPM Racing RC car'),
  org=('Formula Student Academy · UPM Racing', 'Formula Student Academy · UPM Racing'),
  es=['Un coche radiocontrolado diseñado, fabricado y probado en equipo dentro de la academia de Formula Student. Hicimos el ciclo completo, desde el concepto hasta la fabricación, con la vista puesta en que fuera adaptable, rápido y seguro.',
      ['Suspensión trasera con juntas cardan: un único eje motriz y, aun así, movimiento vertical independiente en cada rueda para mejorar la tracción.',
       'Módulo de dirección propio, con su geometría de suspensión, integrado en la parte delantera del chasis.',
       'Electrónica y control modulares con Arduino y Bluetooth, con un protocolo de seguridad por etapas (TSMS, Ready To Drive y Motor On).',
       'Piezas impresas en 3D en PLA y ABS según la función de cada una, fabricadas con el FabLab de la ETSIDI.'],
      'Mi parte estuvo en el diseño en CAD y la validación por elementos finitos de la suspensión, la disposición de la transmisión trasera con junta cardan y la integración de la electrónica. Al final defendimos el diseño ante ingenieros de la industria.',
      'La electrónica la monté yo: un Arduino que recibe las órdenes por Bluetooth desde una aplicación en la tableta, un driver IBT-2 para el motor de tracción, un servo para la dirección y un pack de baterías de litio, todo sobre soportes impresos.',
      'Del estudio de los ángulos de la junta cardan salió después un pequeño programa que dibuja el layout y los ángulos. Lo convertí en el <a href="../diseno-mecanico/junta-cardan/">simulador de doble junta cardan</a> de esta web.'],
  en=['A radio controlled car designed, built and tested as a team in the Formula Student academy. We went through the whole cycle, from concept to manufacturing, aiming for a car that was adaptable, fast and safe.',
      ['Rear suspension with universal joints: a single driven axle and still independent vertical travel at each wheel for better traction.',
       'Our own steering module, with its suspension geometry, built into the front of the chassis.',
       'Modular electronics and control with Arduino and Bluetooth, with a staged safety protocol (TSMS, Ready To Drive and Motor On).',
       'Parts printed in 3D in PLA or ABS depending on their function, made with the ETSIDI FabLab.'],
      'My part was the CAD design and finite element validation of the suspension, the layout of the rear drivetrain with the universal joint and the integration of the electronics. At the end we defended the design in front of engineers from industry.',
      'I built the electronics myself: an Arduino that receives commands over Bluetooth from a tablet app, an IBT-2 driver for the drive motor, a servo for the steering and a lithium battery pack, all on printed mounts.',
      'The study of the universal joint angles later turned into a small program that draws the layout and the angles. I made it into the <a href="../diseno-mecanico/junta-cardan/">double universal joint simulator</a> on this site.'],
  chips=(['CAD', 'FEA', 'Juntas cardan', 'Arduino', 'Impresión 3D', 'Trabajo en equipo'], ['CAD', 'FEA', 'Universal joints', 'Arduino', '3D printing', 'Teamwork']),
  media=[('i', 'rc-cad.jpg', 'Modelo completo en CAD.', 'Full CAD model.'),
         ('i', 'rc-electronica.jpg', 'Electrónica y control por Bluetooth.', 'Electronics and Bluetooth control.'),
         ('i', 'rc-render-entorno.jpg', 'Render final del prototipo.', 'Final render of the prototype.'),
         ('i', 'rc-piezas-impresas.jpg', 'Dirección de piñón y cremallera lista para imprimir.', 'Rack and pinion steering ready to print.'),
         ('v', 'rc-pruebas', 'Primeras pruebas de conducción.', 'First driving tests.'),
         ('v', 'rc-giro', 'Giro con la dirección propia.', 'Turning with our own steering.'),
         ('i', 'rc-fem-brazo-malla.jpg', 'Malla del brazo de suspensión en HyperMesh.', 'Suspension arm mesh in HyperMesh.'),
         ('i', 'rc-fem-brazo-tension.jpg', 'Tensión de Von Mises en el brazo: el pico aparece junto al alojamiento.', 'Von Mises stress in the arm: the peak sits next to the bearing housing.'),
         ('i', 'rc-fem-suelo-tension.jpg', 'Tensión en el suelo del coche con apoyos laterales.', 'Stress in the car floor with side supports.'),
         ('i', 'rc-fem-suelo-desplazamiento.jpg', 'Desplazamiento del suelo bajo carga.', 'Floor displacement under load.'),
         ('i', 'rc-equipo.jpg', 'El coche terminado, el día de la presentación.', 'The finished car on presentation day.')]),

 dict(id='admision', when=('2025 – 2027', '2025 – 2027'),
  title=('Sistema de admisión', 'Intake system'), org=('UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
  es=['Desarrollo del sistema de admisión de la moto del equipo, integrado en el modelo CAD de la moto completa junto al chasis y el resto de sistemas.',
      'Es un proyecto confidencial hasta la competición de MotoStudent en MotorLand, en octubre de 2027, así que por ahora solo puedo enseñar este vídeo. Después de la carrera contaré el diseño completo.'],
  en=['Development of the intake system of the team bike, integrated into the CAD model of the complete bike together with the chassis and the other systems.',
      'The project is confidential until the MotoStudent competition at MotorLand in October 2027, so for now this video is all I can show. After the race I will explain the full design.'],
  chips=(['Admisión', 'CAD', 'Integración'], ['Intake', 'CAD', 'Integration']),
  media=[('v', 'admision-cad', 'Recorrido por el modelo CAD de la moto.', 'A walk through the CAD model of the bike.')]),

 dict(id='estribo', story=True, when=('2025 – 2026', '2025 – 2026'),
  title=('Estribos de aluminio mecanizado', 'Machined aluminium footpegs'), org=('UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
  es=['Los estribos de la moto, diseñados desde cero para sustituir a los que el equipo compraba. Los dimensioné a flexión, para el caso de levantar la moto apoyándose en ellos, y a impacto en caída, con un pequeño programa en Python de cálculo a fatiga que más tarde se convirtió en el <a href="../diseno-mecanico/calculo-ejes/">Ultimate Shaft Solver</a>.',
      'El cálculo mostró que sobraba material, así que fui quitándolo paso a paso, comprobando vibraciones y fatiga y sin perder de vista que la pieza siguiera siendo fácil de mecanizar. El resultado pesa hasta un 60 % menos que los estribos comerciales y ahora el equipo los fabrica en su propia CNC.',
      'Estamos preparando un documento completo con el diseño y las simulaciones. Mientras tanto, aquí está el <a href="docs/dimensionado_estribo_fatiga.py" download>script de dimensionado a fatiga en Python</a> que usé.'],
  en=['The footpegs of the bike, designed from scratch to replace the ones the team used to buy. I sized them for bending, for when someone lifts the bike by standing on them, and for impact in a crash, with a small Python fatigue program that later became the <a href="../diseno-mecanico/calculo-ejes/">Ultimate Shaft Solver</a>.',
      'The calculation showed there was material to spare, so I removed it step by step, checking vibration and fatigue and keeping the part easy to machine. The result weighs up to 60 % less than the commercial footpegs, and the team now makes them on its own CNC.',
      'We are preparing a full document with the design and the simulations. Meanwhile, here is the <a href="docs/dimensionado_estribo_fatiga.py" download>Python fatigue sizing script</a> I used (comments in Spanish).'],
  chips=(['Diseño mecánico', 'Fatiga', 'Python', 'Mecanizado CNC'], ['Mechanical design', 'Fatigue', 'Python', 'CNC machining']),
  media=[('i', 'estribo-pieza.jpg', 'Estribo comercial de referencia, el que comprábamos.', 'The commercial reference footpeg we used to buy.'),
         ('i', 'estribo-mecanizado.jpg', 'Nuestro estribo.', 'Our footpeg.'),
         ('v', 'estribo-montado', 'Estribo montado en la moto.', 'Footpeg fitted on the bike.'),
         ('v', 'estribo-moto', 'Detalle del estribo montado.', 'Close up of the fitted footpeg.'),
         ('v', 'estribo-comparacion', 'Nuestro estribo junto a uno comercial.', 'Our footpeg next to a commercial one.')]),

 dict(id='motor-ktm', when=('2025 – 2026', '2025 – 2026'),
  title=('Reparación y mantenimiento de un motor de competición KTM', 'Repair and maintenance of a KTM racing engine'),
  org=('UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
  es=['Reparación y mantenimiento del motor KTM 250 SX-F de la moto del equipo. Desmontamos el motor para revisarlo por dentro: cárter y rodamientos, cilindro, culata y distribución, caja de cambios, embrague, transmisión primaria y circuito de aceite.',
      'A lo largo de la temporada hemos tenido varias roturas y averías en el motor, y cada una ha sido una reparación distinta. Eso nos ha obligado a aprender mucho sobre lo que pasa dentro de un motor de competición: cómo se desgasta, cómo falla y qué hay que revisar para que no vuelva a pasar.',
      'Las limaduras en el tapón magnético y las marcas en la pared del cilindro son las pistas que te dicen qué ha pasado dentro antes de abrir nada más. Aprender a leerlas, seguir el manual de taller y volver a montar con los pares y holguras correctos es la parte del trabajo que más se parece a lo que hace un equipo de carreras de verdad.'],
  en=['Repair and maintenance of the KTM 250 SX-F engine of the team bike. We took the engine apart to check it inside: crankcase and bearings, cylinder, head and valve train, gearbox, clutch, primary drive and oil circuit.',
      'During the season we have had several failures and breakages, and each one was a different repair. That forced us to learn a lot about what happens inside a racing engine: how it wears, how it fails and what has to be checked so it does not happen again.',
      'Metal shavings on the magnetic plug and marks on the cylinder wall are the clues that tell you what happened inside before opening anything else. Learning to read them, following the workshop manual and reassembling with the right torques and clearances is the part of the job closest to what a real race team does.'],
  chips=(['KTM 250 SX-F', 'Diagnóstico', 'Mantenimiento', 'Taller'], ['KTM 250 SX-F', 'Diagnosis', 'Maintenance', 'Workshop']),
  media=[('i', 'motor-engranajes.jpg', 'Engranajes con la tapa lateral desmontada.', 'Gears with the side cover removed.'),
         ('i', 'motor-cilindro.jpg', 'Inspección de la pared del cilindro.', 'Inspecting the cylinder wall.'),
         ('i', 'motor-tapon.jpg', 'Tapón magnético con limaduras.', 'Magnetic plug with metal shavings.'),
         ('i', 'motor-carter-1.jpg', 'Semicárter con los rodamientos a la vista.', 'Crankcase half with the bearings exposed.'),
         ('i', 'motor-carter-2.jpg', 'Revisión del cárter abierto.', 'Checking the open crankcase.'),
         ('i', 'estribo-taller.jpg', 'Trabajo en el taller con piezas de la moto.', 'Workshop work on bike parts.'),
         ('v', 'motor-culata', 'Culata y distribución.', 'Cylinder head and valve train.'),
         ('v', 'motor-eje', 'Revisión de un eje de la caja.', 'Checking a gearbox shaft.'),
         ('v', 'motor-embrague', 'Revisión de la campana de embrague.', 'Checking the clutch basket.'),
         ('v', 'motor-pieza', 'Revisando el desgaste de una pieza dañada.', 'Checking the wear on a damaged part.')]),

 dict(id='cam', when=('2026', '2026'),
  title=('Del CAD al CNC: diseño, CAM y programación Fagor', 'From CAD to CNC: design, CAM and Fagor programming'),
  org=('Fabricación asistida por ordenador · UPM', 'Computer aided manufacturing · UPM'),
  es=['Un proyecto completo de fabricación de una pieza, de principio a fin. Hicimos todo el CAD de la pieza, la preforma y la mordaza que la sujeta, y después preparamos la fabricación por dos caminos: el CAM en Fusion 360 y el programa CNC escrito a mano para un control Fagor.',
      'En el CAM definimos cada operación (planeado, desbaste y acabado de la isla, cajeras, taladros, rebajes y chaflán) y simulamos las trayectorias. Las herramientas y las condiciones de corte las seleccionamos con las herramientas de Sandvik Coromant para el material de la pieza, y con ellas ajustamos avances y velocidades.',
      'El programa Fagor lo escribimos entero en código G, con sus orígenes, cambios de herramienta y ciclos repetitivos, y lo comprobamos en el simulador.',
      'Documentos: <a href="docs/programa-cnc-fagor.pdf">programa CNC por operaciones (PDF)</a> · <a href="docs/programa-fagor.nc">código Fagor (.nc)</a> · <a href="docs/datos-corte-planeado.pdf">datos de corte Sandvik, planeado (PDF)</a> · <a href="docs/datos-corte-cajeras.pdf">datos de corte Sandvik, cajeras (PDF)</a>'],
  en=['A complete manufacturing project for one part, from start to finish. We did all the CAD of the part, the stock and the vice jaws that hold it, and then prepared manufacturing in two ways: CAM in Fusion 360 and a CNC program written by hand for a Fagor control.',
      'In CAM we defined every operation (facing, roughing and finishing of the island, pockets, holes, side steps and chamfer) and simulated the toolpaths. We chose the tools and cutting conditions with Sandvik Coromant tools for the part material and used them to set feeds and speeds.',
      'We wrote the whole Fagor program in G code, with its work offsets, tool changes and repeat cycles, and checked it in the simulator.',
      'Documents: <a href="docs/programa-cnc-fagor.pdf">CNC program by operation (PDF, Spanish)</a> · <a href="docs/programa-fagor.nc">Fagor code (.nc)</a> · <a href="docs/datos-corte-planeado.pdf">Sandvik cutting data, facing (PDF)</a> · <a href="docs/datos-corte-cajeras.pdf">Sandvik cutting data, pockets (PDF)</a>'],
  chips=(['CAD', 'Fusion 360 CAM', 'Fagor', 'Código G', 'Sandvik Coromant', 'Utillajes'], ['CAD', 'Fusion 360 CAM', 'Fagor', 'G code', 'Sandvik Coromant', 'Fixtures']),
  media=[('i', 'cam-brida.jpg', 'Operaciones de la pieza en Fusion 360, del planeado al chaflán.', 'Part operations in Fusion 360, from facing to chamfer.'),
         ('i', 'cam-plano-pieza.jpg', 'Plano de la pieza.', 'Part drawing.'),
         ('i', 'cam-sandvik.jpg', 'Selección de herramienta y datos de corte con Sandvik.', 'Tool selection and cutting data with Sandvik.'),
         ('i', 'cam-simulacion.jpg', 'Simulación de las trayectorias.', 'Toolpath simulation.'),
         ('i', 'cam-adaptativo.jpg', 'Desbaste adaptativo del material restante.', 'Adaptive roughing of the remaining stock.'),
         ('v', 'cam-croquis', 'CAD 1. Croquis de la pieza.', 'CAD 1. Part sketch.'),
         ('v', 'cam-modelo', 'CAD 2. Modelo 3D de la pieza y el utillaje.', 'CAD 2. 3D model of the part and fixture.'),
         ('v', 'cam-utillaje', 'CAD 3. Pieza y utillaje listos para el CAM.', 'CAD 3. Part and fixture ready for CAM.')]),

 dict(id='rodadas', when=('2025 – 2026', '2025 – 2026'),
  title=('Rodadas y pruebas en pista', 'Track days and testing'), org=('UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
  es=['Las jornadas en circuito con la moto del equipo: preparación en el box, arranque y comprobaciones antes de salir y seguimiento desde el muro mientras rueda el piloto.',
      'Es donde se ve si lo que has diseñado y montado en el taller aguanta de verdad, y donde salen los problemas que luego toca resolver.'],
  en=['Days at the circuit with the team bike: preparation in the garage, start up and checks before going out, and following the rider from the pit wall.',
      'This is where you find out whether what you designed and built in the workshop really holds up, and where the problems you then have to solve show up.'],
  chips=(['Pista', 'Puesta a punto', 'Trabajo en equipo'], ['Track', 'Setup', 'Teamwork']),
  media=[('i', 'motostudent-equipo.jpg', 'Con parte del equipo y la moto.', 'With part of the team and the bike.'),
         ('i', 'motostudent-moto.jpg', 'La moto del equipo en el box.', 'The team bike in the garage.'),
         ('v', 'rodada-muro', 'En el muro durante una jornada de pruebas.', 'On the pit wall during a test day.'),
         ('v', 'rodada-box', 'Preparando la moto en el box.', 'Preparing the bike in the garage.'),
         ('v', 'rodada-arranque', 'Arranque y comprobaciones antes de salir.', 'Start up and checks before going out.'),
         ('v', 'rodada-pista', 'La moto rodando en pista.', 'The bike out on track.')]),

 dict(id='escape', when=('2025 – 2026', '2025 – 2026'),
  title=('Fabricación del escape', 'Exhaust manufacturing'), org=('UPM MotoStudent Petrol', 'UPM MotoStudent Petrol'),
  es=['Apoyo en la fabricación del escape de la moto del equipo, en el taller de la escuela: corte y amolado de los tramos de tubo, preparación de las uniones y soldadura.',
      'Es trabajo de taller puro, pero me sirvió para entender cómo se traduce un diseño de escape en piezas reales y qué detalles del diseño facilitan o complican la fabricación.'],
  en=['Support in manufacturing the exhaust of the team bike in the school workshop: cutting and grinding the tube sections, preparing the joints and welding.',
      'It is pure workshop work, but it showed me how an exhaust design turns into real parts and which design details make manufacturing easier or harder.'],
  chips=(['Taller', 'Soldadura MIG', 'Corte y amolado', 'Fabricación'], ['Workshop', 'MIG welding', 'Cutting and grinding', 'Manufacturing']),
  media=[('i', 'escape-amolado.jpg', 'Amolado de un tramo de tubo.', 'Grinding a tube section.'),
         ('i', 'escape-corte.jpg', 'Corte de tubo.', 'Cutting tube.'),
         ('i', 'escape-soldadura.jpg', 'Soldadura de un tramo del escape.', 'Welding an exhaust section.'),
         ('v', 'escape-moto', 'El escape montado en la moto.', 'The exhaust fitted on the bike.')]),

 dict(id='casa-termica', when=('Ensayo', 'Test'),
  title=('Casa térmica: conducción en paredes compuestas', 'Thermal house: conduction through composite walls'),
  org=('Transmisión de calor · UPM', 'Heat transfer · UPM'),
  es=['Ensayo en grupo sobre conducción en régimen estacionario. Una fuente de calor dentro de una caja cerrada calienta cuatro paredes distintas: vidrio, pladur y dos paredes compuestas de poliespán, madera y cámara de aire.',
      'Con termopares a ambos lados de cada capa medimos las temperaturas hasta llegar al régimen estacionario y, a partir de ellas, calculamos el flujo de calor, la conductividad de cada material, los coeficientes de convección y el coeficiente global de cada pared, siempre con su incertidumbre.',
      'Lo interesante fue ver cuánto pesa cada capa en el aislamiento: el poliespán, con una conductividad del orden de 0,02 W/(m·K), se lleva casi todo el salto de temperatura, mientras que en la madera de al lado apenas cae medio grado.'],
  en=['A group test on steady state conduction. A heat source inside a closed box heats four different walls: glass, plasterboard and two composite walls of polystyrene, wood and an air gap.',
      'With thermocouples on both sides of each layer we measured temperatures until steady state and from them calculated the heat flux, the conductivity of each material, the convection coefficients and the overall coefficient of each wall, always with its uncertainty.',
      'The interesting part was seeing how much each layer contributes to insulation: the polystyrene, with a conductivity around 0.02 W/(m·K), takes almost the whole temperature drop, while the wood next to it loses barely half a degree.'],
  chips=(['Termopares', 'Conducción', 'Convección', 'Incertidumbre'], ['Thermocouples', 'Conduction', 'Convection', 'Uncertainty']),
  media=[('i', 'casa-termica-montaje.jpg', 'Montaje con las cuatro paredes.', 'Setup with the four walls.'),
         ('i', 'casa-termica-medidas.jpg', 'Lectura de temperaturas en régimen estacionario.', 'Reading temperatures at steady state.')]),

 dict(id='fotoelasticidad', when=('Ensayo', 'Test'),
  title=('Fotoelasticidad', 'Photoelasticity'), org=('Ensayo de fotoelasticidad · UPM', 'Photoelasticity test · UPM'),
  es=['Ensayo con un polariscopio. Una probeta de material birrefringente con un agujero central se carga a flexión y, con luz polarizada, el campo de tensiones se hace visible como franjas de colores.',
      'Al aumentar la carga aparecen más franjas isocromáticas y se agrupan alrededor del agujero y de los apoyos, que es justo donde se concentran las tensiones. Es la forma más directa que he visto de comprobar a simple vista lo que luego calculas con un factor de concentración o con elementos finitos.'],
  en=['A test with a polariscope. A specimen of birefringent material with a central hole is loaded in bending and, under polarised light, the stress field becomes visible as coloured fringes.',
      'As the load increases more isochromatic fringes appear and gather around the hole and the supports, exactly where stress concentrates. It is the most direct way I have seen to check by eye what you later calculate with a concentration factor or finite elements.'],
  chips=(['Fotoelasticidad', 'Concentración de tensiones', 'Ensayo experimental'], ['Photoelasticity', 'Stress concentration', 'Experimental testing']),
  media=[('v', 'fotoelasticidad', 'Franjas isocromáticas al cargar la probeta.', 'Isochromatic fringes as the specimen is loaded.'),
         ('v', 'fotoelasticidad-ensayo', 'El ensayo completo, con la explicación del fundamento.', 'The full test, with the theory behind it.')]),

 dict(id='gopro', when=('DAO', 'CAD course'),
  title=('Soporte para GoPro', 'GoPro mount'), org=('Dibujo asistido por ordenador · UPM', 'Computer aided drawing · UPM'),
  es=['Trabajo en grupo de la asignatura de DAO: modelar en Inventor una GoPro real con su carcasa y dos soportes, uno angular y otro de cabeza, y sacar el juego completo de planos. Empezamos midiendo las piezas físicas y acotando sobre fotos, y a partir de ahí levantamos cada pieza, el ensamblaje y las vistas explosionadas.',
      'Yo me encargué del plano de conjunto, con sus cortes y ajustes, del soporte de cabeza y del tornillo de fijación, además de montar el ensamblaje y la presentación explosionada de los dos soportes.'],
  en=['A group project for the CAD drawing course: model a real GoPro in Inventor with its housing and two mounts, an angled one and a head mount, and produce the full set of drawings. We started by measuring the physical parts and dimensioning on photos, and from there built each part, the assembly and the exploded views.',
      'I took care of the assembly drawing, with its sections and fits, the head mount and the clamping screw, and I built the assembly and the exploded presentation of both mounts.'],
  chips=(['Inventor', 'Ensamblaje', 'Planos', 'Vistas explosionadas'], ['Inventor', 'Assembly', 'Drawings', 'Exploded views']),
  media=[('i', 'gopro-explosionado-angular.jpg', 'Vista explosionada del soporte angular.', 'Exploded view of the angled mount.'),
         ('i', 'gopro-conjunto.jpg', 'Plano de conjunto con cortes y ajustes.', 'Assembly drawing with sections and fits.'),
         ('i', 'gopro-explosionado-cabeza.jpg', 'Vista explosionada del soporte de cabeza.', 'Exploded view of the head mount.'),
         ('i', 'gopro-medidas-1.jpg', 'Toma de medidas.', 'Taking measurements.'),
         ('i', 'gopro-tornillo.jpg', 'Plano del tornillo de fijación.', 'Clamping screw drawing.'),
         ('v', 'gopro-plano', 'Plano de una de las piezas.', 'Drawing of one of the parts.')]),

 dict(id='kart', when=('desde 2023', 'since 2023'),
  title=('Restauración de un kart de competición', 'Racing kart restoration'), org=('Proyecto personal', 'Personal project'),
  es=['Un kart de competición de los años 2000 que estoy devolviendo a pista por mi cuenta, revisando el chasis, los mandos, el freno y la transmisión, y diseñando en CAD las piezas que hay que rehacer.',
      'Las piezas que ya no se encuentran las fabrico o las adapto, con soldadura MIG cuando hace falta, y ajusto holguras y tolerancias para que todo vuelva a trabajar como debe. Es donde más he aprendido de taller: medir, desmontar, entender por qué algo falla y arreglarlo con lo que hay.'],
  en=['A racing kart from the 2000s that I am bringing back to the track on my own, going through the chassis, controls, brakes and transmission, and designing in CAD the parts that need to be remade.',
      'Parts that can no longer be found I make or adapt, with MIG welding when needed, and I adjust clearances and tolerances so everything works as it should again. It is where I have learned the most about workshop work: measuring, taking things apart, understanding why something fails and fixing it with what you have.'],
  chips=(['Taller', 'Soldadura MIG', 'Fabricación a medida', 'Puesta a punto'], ['Workshop', 'MIG welding', 'Custom parts', 'Setup']),
  media=[('v', 'kart-vista', 'El kart en el taller de casa.', 'The kart in my home workshop.'),
         ('v', 'kart-taller', 'Trabajando en el kart en el taller.', 'Working on the kart in the workshop.'),
         ('v', 'kart-freno-1', 'Revisión del sistema de freno.', 'Checking the brake system.'),
         ('v', 'kart-freno-2', 'Montaje del freno en el chasis.', 'Fitting the brake to the chassis.'),
         ('v', 'kart-bomba', 'Bomba de freno y varillaje.', 'Brake master cylinder and linkage.'),
         ('v', 'kart-medida', 'Midiendo una pieza para modelarla en CAD.', 'Measuring a part to model it in CAD.')]),

 dict(id='ema', when=('julio 2024', 'July 2024'),
  title=('Mecánica básica de motocicletas', 'Motorcycle mechanics course'), org=('EMA Competición', 'EMA Competición'),
  es=['Formación práctica en taller con el equipo de EMA Competición, antes de entrar en MotoStudent. Fue mi primer contacto serio con una moto de competición por dentro, y mucho de lo que aprendí ahí lo uso ahora en el equipo.',
      ['Montaje completo de la moto e integración de sistemas: colocación del motor, recorrido del cableado y cómo la distribución de los componentes y sus interferencias afectan a la dinámica.',
       'Montaje y desmontaje de neumáticos en la llanta y equilibrado de ruedas para evitar vibraciones y asegurar la estabilidad en pista.',
       'Inspección y mantenimiento de motores de dos y cuatro tiempos: diagnóstico de fallos habituales, desgaste de componentes y mantenimiento preventivo.']],
  en=['Practical workshop training with the EMA Competición team, before I joined MotoStudent. It was my first serious look inside a racing bike, and a lot of what I learned there I now use in the team.',
      ['Full assembly of the bike and system integration: engine placement, wiring routes and how component layout and interference affect the dynamics.',
       'Fitting and removing tyres on the rim and balancing wheels to avoid vibration and keep the bike stable on track.',
       'Inspection and maintenance of two stroke and four stroke engines: diagnosing common faults, component wear and preventive maintenance.']],
  chips=(['Mecánica de motos', 'Motores 2T y 4T', 'Equilibrado', 'Diagnóstico'], ['Motorcycle mechanics', '2T and 4T engines', 'Balancing', 'Diagnosis']),
  media=[('i', 'ema-equilibrado.jpg', 'Equilibrado de rueda.', 'Wheel balancing.'),
         ('i', 'ema-montaje.jpg', 'Montaje e integración.', 'Assembly and integration.'),
         ('i', 'ema-motor.jpg', 'Mantenimiento de motor.', 'Engine maintenance.')]),
]

e = html.escape
import hashlib
def V(rel):
    '''Añade ?v=<hash> para que el navegador no use una copia vieja al publicar cambios.'''
    full = os.path.normpath(os.path.join(P, rel))
    return rel + '?v=' + hashlib.md5(open(full, 'rb').read()).hexdigest()[:8]

def L(es, en, tag='span', cls='', raw=False):
    a, b = (es, en) if raw else (e(es), e(en))
    c = f' {cls}' if cls else ''
    return f'<{tag} class="l-es{c}">{a}</{tag}><{tag} class="l-en{c}">{b}</{tag}>'

def body(items):
    out = []
    for it in items:
        if isinstance(it, list):
            out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in it) + '</ul>')
        else:
            out.append(f'<p>{it}</p>')
    return '\n'.join(out)

def vid(name, cls):
    return (f'<video class="{cls}" data-src="video/{name}.mp4" poster="video/{name}.jpg" muted loop playsinline '
            f'disablepictureinpicture disableremoteplayback preload="none" tabindex="-1" aria-hidden="true"></video>')


STEPS = [
  ('Diseñado desde cero', 'Designed from scratch',
   'Para sustituir al estribo comercial que compraba el equipo.', 'To replace the commercial footpeg the team used to buy.', 'left', None),
  ('Flexión e impacto', 'Bending and impact',
   'Dimensionado para cuando se levanta la moto apoyándose en él y para el golpe en una caída.', 'Sized for lifting the bike by standing on it and for the hit in a crash.', 'left', None),
  ('menos peso', 'less weight',
   'que los estribos comerciales. El cálculo mostró que sobraba material y lo fui quitando paso a paso.', 'than the commercial footpegs. The calculation showed there was material to spare, so I removed it step by step.', 'right', 60),
  ('Fatiga, en Python', 'Fatigue, in Python',
   'Un programa propio: aluminio 6082-T6, Goodman para fatiga y Langer para la estática, con un concentrador Kf de 1,7 y la vida estimada con la curva S-N. Después se convirtió en el <a href="../diseno-mecanico/calculo-ejes/">Ultimate Shaft Solver</a>. <a class="dl" href="docs/dimensionado_estribo_fatiga.py" download>Ver el script de dimensionado (Python)</a>', 'My own program: 6082-T6 aluminium, Goodman for fatigue and Langer for static yield, with a stress concentration factor Kf of 1.7 and life estimated from the S-N curve. It later became the <a href="../diseno-mecanico/calculo-ejes/">Ultimate Shaft Solver</a>. <a class="dl" href="docs/dimensionado_estribo_fatiga.py" download>See the sizing script (Python, in Spanish)</a>', 'left', None),
  ('Fabricado por el equipo', 'Made by the team',
   'Ahora el equipo los mecaniza en su propia CNC.', 'The team now machines them on its own CNC.', 'right', None),
]
def story_html():
    steps = []
    for k, (h_es, h_en, t_es, t_en, side, count) in enumerate(STEPS):
        big = f'<div class="big"><span class="minus">−</span><span data-count="{count}">0</span><span class="pct">%</span></div>' if count else ''
        steps.append(f'<div class="story-step {side}" data-step="{k}"><span class="n">0{k+1} / 0{len(STEPS)}</span>{big}'
                     f'<h3>{L(h_es, h_en)}</h3><p>{L(t_es, t_en, raw=True)}</p></div>')
    return f'''
<section class="story" id="estribo-3d" aria-label="Estribo">
  <div class="stage">
    <div class="word back" aria-hidden="true">{L('ESTRIBO', 'FOOTPEG')}</div>
    <canvas class="model" aria-hidden="true"></canvas>
    <div class="word front" aria-hidden="true">{L('ESTRIBO', 'FOOTPEG')}</div>
    <div class="story-head"><span class="when">UPM MotoStudent Petrol · 2025 – 2026</span><h2>{L('Estribos de aluminio mecanizado', 'Machined aluminium footpegs')}</h2></div>
    {''.join(steps)}
    <div class="dots">{''.join('<i></i>' for _ in STEPS)}</div>
    <p class="model-note">{L('Modelo 3D simplificado', 'Simplified 3D model')}</p>
    <p class="scroll-hint">{L('Baja', 'Scroll')}</p>
  </div>
</section>'''


def cards_html():
    out = []
    for k, p in enumerate(PROJECTS):
        bg = os.path.exists(os.path.join(P, 'video', f'bg-{p["id"]}.mp4'))
        img = next((m[1] for m in p['media'] if m[0] == 'i'), None)
        poster = f'video/bg-{p["id"]}.jpg' if bg else f'img/{img}'
        prev = f' data-preview="video/bg-{p["id"]}.mp4"' if bg else ''
        out.append(f'<a class="card reveal" href="#{p["id"] if not p.get("story") else "estribo-3d"}"{prev}>'
                   f'<img src="{poster}" alt="" loading="lazy"><span class="num">{k+1:02d}</span>'
                   f'<span class="meta"><span class="when">{L(*p["when"])}</span><span class="t">{L(*p["title"])}</span>'
                   f'<span class="o">{L(*p["org"])}</span></span></a>')
    return '<section class="index" id="indice"><div class="index-head reveal"><span class="when">' + L('Índice', 'Index') + \
           '</span><h2>' + L(f'{len(PROJECTS)} proyectos', f'{len(PROJECTS)} projects') + '</h2></div><div class="cards">' + ''.join(out) + '</div></section>'

def marquee(es, en):
    rep = lambda t: ' '.join([t] * 6)
    return f'<div class="marquee" aria-hidden="true"><div class="track">{L(rep(es), rep(en))}</div></div>'

STATEMENT = ('Diseñar, calcular, fabricar y probarlo en pista. Esto es lo que he hecho en cada proyecto y lo que he aprendido haciéndolo.',
             'Design it, calculate it, build it and test it on track. This is what I did in each project and what I learned doing it.')
def statement():
    w = lambda t: ' '.join(f'<span class="w">{x}</span>' for x in e(t).split())
    return f'<section class="statement"><p class="words l-es">{w(STATEMENT[0])}</p><p class="words l-en">{w(STATEMENT[1])}</p></section>'

def project(p):
    vert, horiz, imgs = [], [], []
    for m in p['media']:
        if m[0] == 'v':
            w, h = dims(m[1])
            (horiz if w > h else vert).append(m)
        else:
            imgs.append(m)
    bg = os.path.exists(os.path.join(P, 'video', f'bg-{p["id"]}.mp4'))
    rails = {'left': [], 'right': []}
    for k, m in enumerate(vert):
        side = 'left' if k % 2 == 0 else 'right'
        rails[side].append(f'<figure class="vclip reveal from-{side}">{vid(m[1], "clip")}<figcaption>{L(m[2], m[3])}</figcaption></figure>')
    hz = ''.join(f'<figure class="hclip reveal grow">{vid(m[1], "clip")}<figcaption>{L(m[2], m[3])}</figcaption></figure>' for m in horiz)
    gal = ''
    if imgs:
        gal = '<div class="gallery">' + ''.join(
            f'<figure class="reveal"><img src="img/{m[1]}" alt="{e(m[2])}" loading="lazy"><figcaption>{L(m[2], m[3])}</figcaption></figure>' for m in imgs) + '</div>'
    chips = '<div class="chips">' + ''.join(f'<span>{x}</span>' for x in p['chips'][0]) + '</div>'
    chips_en = '<div class="chips">' + ''.join(f'<span>{x}</span>' for x in p['chips'][1]) + '</div>'
    bgv = f'<div class="bgwrap" aria-hidden="true">{vid("bg-" + p["id"], "bg")}</div>' if bg else ''
    if p.get('story'):
        es_body = '<p>' + p['es'][-1] + '</p>'
        en_body = '<p>' + p['en'][-1] + '</p>'
    else:
        es_body, en_body = body(p['es']), body(p['en'])
    return (story_html() if p.get('story') else '') + f'''
<section class="proj{' has-bg' if bg else ''}{' no-rails' if not vert else ''}{'' if PROJECTS.index(p) % 3 == 2 else ' azul'}" id="{p['id']}">
  {bgv}
  <div class="proj-grid">
    <aside class="rail left">{''.join(rails['left'])}</aside>
    <div class="content">
      <header class="reveal">
        <span class="when">{L(*p['when'])}</span>
        <h2>{L(*p['title'])}</h2>
        <p class="org">{L(*p['org'])}</p>
      </header>
      <div class="text reveal l-es">{es_body}{chips}</div>
      <div class="text reveal l-en">{en_body}{chips_en}</div>
      {hz}
      {gal}
    </div>
    <aside class="rail right">{''.join(rails['right'])}</aside>
  </div>
</section>'''

page = '''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Portfolio · Miguel Ángel Serrano García</title>
  <meta name="description" content="Portfolio de proyectos de Miguel Ángel Serrano García: MotoStudent, CAD y CNC, coche RC de UPM Racing, ensayos y restauración de un kart.">
  <link rel="canonical" href="https://miguelangelserranogarcia.com/portfolio/">
  <link rel="stylesheet" href="''' + V('../assets/style.css') + '''">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&display=swap">
  <link rel="stylesheet" href="''' + V('portfolio.css') + '''">
  <script src="''' + V('../assets/theme.js') + '''"></script>
  <script src="''' + V('../assets/lang.js') + '''"></script>
</head>
<body class="tech">
  <header class="site">
    <div class="wrap">
      <a class="brand" href="../">Miguel Ángel Serrano García</a>
      <nav>
        <a href="./" aria-current="page">Portfolio</a>
        <a href="../diseno-mecanico/">''' + L('Diseño mecánico', 'Mechanical design') + '''</a>
        <a href="../motores-termicos/">''' + L('Motores térmicos', 'Heat engines') + '''</a>
      </nav>
    </div>
  </header>

  <div class="page-head">
    <div class="wrap">
      <p class="eyebrow">''' + L('Sección', 'Section') + '''</p>
      <h1>Portfolio</h1>
      <p class="lead">''' + L('Proyectos y formación práctica, contados con lo que hice en cada uno y lo que me llevé.',
                              'Projects and practical training, told through what I did in each one and what I took from it.') + '''</p>
    </div>
  </div>

  <div class="wipe" aria-hidden="true"></div>
  <main>''' + statement() + cards_html() + marquee('DISEÑO · CÁLCULO · FABRICACIÓN · PISTA ·', 'DESIGN · CALCULATION · MANUFACTURING · TRACK ·') + ''.join(
      (marquee('ENSAYOS · TALLER · APRENDIZAJE ·', 'TESTS · WORKSHOP · LEARNING ·') if p['id'] == 'casa-termica' else '') + project(p) for p in PROJECTS) + '''
  </main>

  <footer class="site"><div class="wrap">© 2026 Miguel Ángel Serrano García</div></footer>
  <script src="''' + V('portfolio.js') + '''"></script>
  <script type="importmap">{"imports":{"three":"./vendor/three/three.module.js","three/addons/":"./vendor/three/addons/"}}</script>
  <script type="module" src="''' + V('estribo3d.js') + '''"></script>
</body>
</html>
'''
open(os.path.join(P, 'index.html'), 'w').write(page)
print('ok', len(page))
