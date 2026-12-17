# Cómo se hace un video de ZeroLogic. con este kit

Canal: "¿Qué pasaría si…?" en segunda persona, 3D propio hecho en código (Three.js), narrado.
Ejemplos completos y aprobados: `../submarino` (el mejor), `../ascensor`, `../avion`. Antes de escribir escenas, leer `../submarino/planos.js` y `../submarino/mundo.js`: ese es el nivel visual mínimo.

## 0. Preparar
Copiar `kit/` a una carpeta de trabajo y `npm install`. `python3 -c "import scipy,playwright"` para comprobar dependencias. Trabajar ahí.

## 1. Guion (4.500 a 5.500 caracteres; 7 a 8 minutos)
- Español neutro con tuteo, sin voseo. Frases muy cortas. Presente. Detalles concretos (una lata de limonada, un reloj de cocina).
- Los primeros 15 segundos ya están en medio de la acción. Nada de "hola" ni "en este video".
- Una pregunta abierta hasta el final, un giro que corrige algo que se creía y un cierre que devuelve la pregunta al que mira.
- Cada video con una forma distinta (cuenta regresiva, cronología, mito contra realidad, caso real, decisión por decisión). No repetir arranque, cierre ni recursos del anterior.
- Verificar cada dato con al menos dos fuentes confiables antes de escribirlo. Si no se confirma, no va. Redondeos con "unos". Cálculos propios, también con "unos".
- Números escritos con letras en el texto para la voz.
- Personas reales: solo con hechos confirmados, con respeto, sin retratos. Sin menores identificados, sin sangre, sin suicidio ni autolesión, sin instrucciones peligrosas, sin política ni guerras actuales.

## 2. Voz
Partir en 4 o 5 bloques. FrameFactory `generar_voz`: `model_id eleven_v3`, `voice_settings {"stability":0.5}`, `velocidad 1`, `base64_en_texto true`.
La respuesta "Error: result exceeds maximum" es lo normal: el audio queda en `/tmp/claude-tool-results/*/…generar_voz-<ms>-….txt`.
No generar dos veces el mismo texto: gasta caracteres.
`python3 frases.py <ms del primer audio>` numera las frases. Pausas en `pausas.json`: `{"gap":{"12":0.8},"radio":{"30":null}}` (silencio extra ANTES de esa frase). `python3 montaje.py` crea `voz.wav`, `guia.json` (tiempos) y `subtitulos.srt`.

## 3. Escenas
Escribir `mundo.js` (modelos, luces, materiales) y `planos.js` (lista `PL=[[frase, adelanto, (t,k,q)=>…]]`, más el bloque final de `../submarino/planos.js` con `ST`, `window.PLANOS`, `window.renderAt`, `window.jpg`, `window.ready=1;`).
- `comun_a.js`: W,H,Q,VE,VF, renderer R, s0(i), s1(i), wd(i,'palabra'), clamp, ss, lerp, sh, rnd, cv, M, add, puff, spr, texturas. `comun_b.js`: post, shot, multi, tx, al, bgc, big, look, arr, desk.
- Un plano cada 2 a 5 segundos. Ningún plano quieto más de 6. Mezclar exterior, interior, detalle, gráfico y mapa.
- Nada en pantalla negra más de 2 segundos salvo que sea a propósito.
- Que sirva también en vertical (`?v=1`): textos con `VE?…:…` y campo de visión con VF.
- Sin marcas, logos, personajes conocidos ni caras reales. Sin marca de agua.
- Tone mapping: los ShaderMaterial propios salen sin él; la niebla se define en sRGB.

## 4. Revisar antes de renderizar
`python3 build.py`; `python3 film.py planos .55 0-40` (p00.jpg…), hojas con `montage` y MIRARLAS todas. Corregir: cámara dentro de objetos, texto tapado, quemado, vacío, pisado.

## 5. Render y sonido
`nohup bash lote.sh &` (unos 70 minutos; tramos de 20 s en `seg/`; borrar un tramo y volver a correr lo rehace). Esperar en primer plano con sleep de hasta 590 s.
Mientras, `sonido.py`: `exec(open('sonido_kit.py').read())`, efectos con `put(tiempo, sonido, volumen, paneo)`, ambientes con `ad(...)`, acordes con `pad(...)`, y `mezclar()`. Ver `../submarino/sonido.py`. Si sale "frases con poco margen", correr el efecto fuera de la palabra o bajarlo.
`bash unir.sh largo.mp4`: revisa negros, volumen (cerca de -15 LUFS, pico < 0) y duración. Mirar una hoja con un cuadro cada 2,5 s de todo el video.

## 6. Miniatura (1920x1080, menos de 2 MB)
Ver `mini_ejemplo.js`: una sola cosa grande a la derecha, dos líneas abajo a la izquierda (2 o 3 palabras en blanco y amarillo, más una cinta amarilla), esquina inferior derecha libre. Que no repita el título. Mirarla en chico.

## 7. Shorts (dos)
`python3 vertical.py`, revisar fotos con `PAG=vertical.html V=1 python3 film.py stills …`, y `bash corto.sh short1 desde hasta`. Entre 30 y 58 segundos. Que arranquen en una frase fuerte y que se entiendan solos. Uno que corte en el momento de más tensión y otro con el dato o caso más sorprendente.

## 8. Subir
`vidiq_video_upload` con `localFile` da un enlace: `bash subir.sh archivo 'enlace'`, y después confirmar con `uploadId` hasta "ready". Miniatura: `vidiq_upload_image` sin imagen, PUT del archivo, y otra vez con `transferId`.
Título con una o dos palabras en MAYÚSCULA, menos de 70 caracteres, concreto y cierto. Descripción corta: dos líneas, capítulos (el primero 0:00), "Video animado en 3D. Algunos números son aproximados.", tres hashtags. Categoría 27.
