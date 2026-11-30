"""Genera las imágenes del README de perfil (estética web de los 90, Windows 95).

Todo es SVG propio, con una fuente de píxeles de 5x7 dibujada acá: se ve igual en cualquier navegador y no
depende de fuentes ni de servicios externos. Correr: python tools/generar.py  (escribe en images/).
"""
import os

SALIDA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'images')

# --- Fuente de píxeles 5x7 ---------------------------------------------------------------------------
G = {
    'A': ['01110', '10001', '10001', '11111', '10001', '10001', '10001'],
    'B': ['11110', '10001', '10001', '11110', '10001', '10001', '11110'],
    'C': ['01110', '10001', '10000', '10000', '10000', '10001', '01110'],
    'D': ['11110', '10001', '10001', '10001', '10001', '10001', '11110'],
    'E': ['11111', '10000', '10000', '11110', '10000', '10000', '11111'],
    'F': ['11111', '10000', '10000', '11110', '10000', '10000', '10000'],
    'G': ['01110', '10001', '10000', '10111', '10001', '10001', '01111'],
    'H': ['10001', '10001', '10001', '11111', '10001', '10001', '10001'],
    'I': ['01110', '00100', '00100', '00100', '00100', '00100', '01110'],
    'J': ['00111', '00010', '00010', '00010', '00010', '10010', '01100'],
    'K': ['10001', '10010', '10100', '11000', '10100', '10010', '10001'],
    'L': ['10000', '10000', '10000', '10000', '10000', '10000', '11111'],
    'M': ['10001', '11011', '10101', '10101', '10001', '10001', '10001'],
    'N': ['10001', '10001', '11001', '10101', '10011', '10001', '10001'],
    'O': ['01110', '10001', '10001', '10001', '10001', '10001', '01110'],
    'P': ['11110', '10001', '10001', '11110', '10000', '10000', '10000'],
    'Q': ['01110', '10001', '10001', '10001', '10101', '10010', '01101'],
    'R': ['11110', '10001', '10001', '11110', '10100', '10010', '10001'],
    'S': ['01111', '10000', '10000', '01110', '00001', '00001', '11110'],
    'T': ['11111', '00100', '00100', '00100', '00100', '00100', '00100'],
    'U': ['10001', '10001', '10001', '10001', '10001', '10001', '01110'],
    'V': ['10001', '10001', '10001', '10001', '10001', '01010', '00100'],
    'W': ['10001', '10001', '10001', '10101', '10101', '10101', '01010'],
    'X': ['10001', '10001', '01010', '00100', '01010', '10001', '10001'],
    'Y': ['10001', '10001', '01010', '00100', '00100', '00100', '00100'],
    'Z': ['11111', '00001', '00010', '00100', '01000', '10000', '11111'],
    '0': ['01110', '10001', '10011', '10101', '11001', '10001', '01110'],
    '1': ['00100', '01100', '00100', '00100', '00100', '00100', '01110'],
    '2': ['01110', '10001', '00001', '00010', '00100', '01000', '11111'],
    '3': ['11110', '00001', '00001', '01110', '00001', '00001', '11110'],
    '4': ['00010', '00110', '01010', '10010', '11111', '00010', '00010'],
    '5': ['11111', '10000', '11110', '00001', '00001', '10001', '01110'],
    '6': ['00110', '01000', '10000', '11110', '10001', '10001', '01110'],
    '7': ['11111', '00001', '00010', '00100', '01000', '01000', '01000'],
    '8': ['01110', '10001', '10001', '01110', '10001', '10001', '01110'],
    '9': ['01110', '10001', '10001', '01111', '00001', '00010', '01100'],
    ' ': ['00000'] * 7,
    '.': ['00000', '00000', '00000', '00000', '00000', '01100', '01100'],
    ',': ['00000', '00000', '00000', '00000', '01100', '00100', '01000'],
    '!': ['00100', '00100', '00100', '00100', '00100', '00000', '00100'],
    '?': ['01110', '10001', '00001', '00010', '00100', '00000', '00100'],
    "'": ['00100', '00100', '01000', '00000', '00000', '00000', '00000'],
    '-': ['00000', '00000', '00000', '11111', '00000', '00000', '00000'],
    ':': ['00000', '01100', '01100', '00000', '01100', '01100', '00000'],
    '/': ['00001', '00010', '00010', '00100', '01000', '01000', '10000'],
    '+': ['00000', '00100', '00100', '11111', '00100', '00100', '00000'],
    '*': ['00000', '10101', '01110', '11111', '01110', '10101', '00000'],
    '#': ['01010', '01010', '11111', '01010', '11111', '01010', '01010'],
    '(': ['00010', '00100', '01000', '01000', '01000', '00100', '00010'],
    ')': ['01000', '00100', '00010', '00010', '00010', '00100', '01000'],
    '&': ['01100', '10010', '10100', '01000', '10101', '10010', '01101'],
    '>': ['01000', '00100', '00010', '00001', '00010', '00100', '01000'],
    '_': ['00000', '00000', '00000', '00000', '00000', '00000', '11111'],
    '@': ['01110', '10001', '10111', '10101', '10111', '10000', '01110'],
}


def ancho(texto, s):
    return len(texto) * 6 * s - s


def pixeles(texto, x, y, s, color, extra=''):
    """Texto en píxeles como un solo <path> (rápido de dibujar). Devuelve el SVG."""
    d = []
    for i, ch in enumerate(texto.upper()):
        gl = G[ch]
        for fila, bits in enumerate(gl):
            col = 0
            while col < 5:
                if bits[col] == '1':
                    ini = col
                    while col < 5 and bits[col] == '1':
                        col += 1
                    px = x + (i * 6 + ini) * s
                    d.append(f'M{px} {y + fila * s}h{(col - ini) * s}v{s}h-{(col - ini) * s}z')
                else:
                    col += 1
    return f'<path d="{"".join(d)}" fill="{color}"{extra}/>'


def centrado(texto, cx, y, s, color, extra=''):
    return pixeles(texto, round(cx - ancho(texto, s) / 2), y, s, color, extra)


# --- Ventana de Windows 95 ---------------------------------------------------------------------------
GRIS, GRIS_OSC, BLANCO, NEGRO, AZUL = '#C0C0C0', '#808080', '#FFFFFF', '#000000', '#000080'


def ventana(x, y, w, h, titulo, color_titulo=AZUL):
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GRIS}"/>
<path d="M{x} {y + h}V{y}H{x + w}" fill="none" stroke="{BLANCO}" stroke-width="2"/>
<path d="M{x} {y + h}H{x + w}V{y}" fill="none" stroke="{NEGRO}" stroke-width="2"/>
<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="20" fill="{color_titulo}"/>
{pixeles(titulo, x + 10, y + 7, 2, BLANCO)}
{boton_x(x + w - 24, y + 6)}'''


def boton_x(x, y):
    return f'''<rect x="{x}" y="{y}" width="16" height="14" fill="{GRIS}"/>
<path d="M{x} {y + 14}V{y}H{x + 16}" fill="none" stroke="{BLANCO}" stroke-width="1.5"/>
<path d="M{x} {y + 14}H{x + 16}V{y}" fill="none" stroke="{NEGRO}" stroke-width="1.5"/>
<path d="M{x + 4} {y + 3}l8 8M{x + 12} {y + 3}l-8 8" stroke="{NEGRO}" stroke-width="2"/>'''


def guardar(nombre, w, h, cuerpo, estilo=''):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges">
<style>{estilo}</style>
{cuerpo}
</svg>
'''
    os.makedirs(SALIDA, exist_ok=True)
    with open(os.path.join(SALIDA, nombre), 'w', encoding='utf-8', newline='\n') as f:
        f.write(svg)


# --- 1. Bienvenida -----------------------------------------------------------------------------------
def bienvenida():
    w, h = 840, 300
    estrellas = []
    import random
    rnd = random.Random(7)
    for i in range(46):
        sx, sy = rnd.randrange(8, w - 8), rnd.randrange(8, h - 8)
        if 120 < sx < 720 and 40 < sy < 262:
            continue
        t = rnd.choice([3, 4, 5, 6])
        tam = rnd.choice([2, 2, 4])
        estrellas.append(f'<rect class="e" x="{sx}" y="{sy}" width="{tam}" height="{tam}" fill="#FFFFFF" '
                         f'style="animation-duration:{t}s;animation-delay:-{rnd.random() * t:.1f}s"/>')
    linea1, linea2 = 'WELCOME TO', "TIZIANO'S HOMEPAGE"
    cuerpo = f'''<rect width="{w}" height="{h}" fill="#008080"/>
<pattern id="dither" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="2" height="2" fill="#006B6B"/><rect x="2" y="2" width="2" height="2" fill="#006B6B"/></pattern>
<rect width="{w}" height="{h}" fill="url(#dither)" opacity=".5"/>
{''.join(estrellas)}
{ventana(120, 40, 600, 222, 'WELCOME.EXE')}
<rect x="134" y="76" width="572" height="172" fill="#000000"/>
{centrado(linea1, 420, 96, 5, '#00FF66')}
{centrado(linea2, 420, 150, 5, '#FFFF00')}
<rect class="cursor" x="{420 + ancho(linea2, 5) // 2 + 5}" y="150" width="12" height="35" fill="#FFFF00"/>
{centrado('C:\\> DEVELOPER FROM SANTA FE, ARGENTINA'.replace(chr(92), '/'), 420, 214, 2, '#C0C0C0')}'''
    estilo = '''.e{animation-name:brillo;animation-iteration-count:infinite;animation-timing-function:steps(1)}
@keyframes brillo{0%{opacity:1}50%{opacity:.15}}
.cursor{animation:parpadeo 1s steps(1) infinite}
@keyframes parpadeo{50%{opacity:0}}'''
    guardar('welcome.svg', w, h, cuerpo, estilo)


# --- 2. Nota que se escribe sola ---------------------------------------------------------------------
def nota():
    w, h = 720, 120
    l1, l2 = "HI! I'M TIZIANO.", 'I BUILD APPS WITH AI AGENTS.'
    s = 3
    x1, x2 = 360 - ancho(l1, s) // 2, 360 - ancho(l2, s) // 2
    n = len(l1) + len(l2)
    # Una tapa por línea que se corre de a una letra: la segunda empieza cuando termina la primera
    t1, t2 = len(l1) * 0.12, len(l2) * 0.12
    cuerpo = f'''{ventana(0, 0, w, h, 'NOTEPAD - HELLO.TXT')}
<rect x="10" y="30" width="{w - 20}" height="{h - 40}" fill="#FFFFFF"/>
{pixeles(l1, x1, 44, s, NEGRO)}
{pixeles(l2, x2, 80, s, NEGRO)}
<clipPath id="hoja"><rect x="10" y="30" width="{w - 20}" height="{h - 40}"/></clipPath>
<g clip-path="url(#hoja)">
<rect class="t1" x="{x1 - 2}" y="42" width="{ancho(l1, s) + 4}" height="26" fill="#FFFFFF"/>
<rect class="t2" x="{x2 - 2}" y="78" width="{ancho(l2, s) + 4}" height="26" fill="#FFFFFF"/>
</g>'''
    paso = 6 * s
    total = t1 + t2 + 4
    estilo = f'''.t1{{animation:e1 {total:.2f}s steps(1) infinite}}
.t2{{animation:e2 {total:.2f}s steps(1) infinite}}
{keyframes('e1', len(l1), paso, 0, t1, total)}
{keyframes('e2', len(l2), paso, t1, t2, total)}'''
    guardar('hello.svg', w, h, cuerpo, estilo)


def keyframes(nombre, letras, paso, inicio, dur, total):
    """La tapa empieza entera y se corre una letra por paso; al final del ciclo vuelve a tapar."""
    filas = [f'0%{{transform:translateX(0)}}']
    for k in range(letras + 1):
        pct = (inicio + dur * k / letras) / total * 100
        filas.append(f'{pct:.2f}%{{transform:translateX({k * paso}px)}}')
    filas.append(f'99.9%{{transform:translateX({letras * paso}px)}}')
    return f'@keyframes {nombre}{{' + ''.join(filas) + '}'


# --- 3. Tarjetas de proyectos ------------------------------------------------------------------------
ICONOS = {
    # 12x12, cada carácter un píxel: . vacío, # oscuro, r rojo, b azul, y amarillo, w blanco, g verde
    'tv': ['............', '..#......#..', '...#....#...', '############', '#bbbbbbbbbb#', '#bwwbbbbbbb#',
           '#bwbbbbbbbb#', '#bbbbbbbbbb#', '#bbbbbbbbbb#', '############', '...##..##...', '............'],
    'mic': ['....####....', '...#wwww#...', '...#wwww#...', '...#wwww#...', '...#wwww#...', '.#.#wwww#.#.',
            '.#..####..#.', '..#......#..', '...######...', '.....##.....', '...######...', '............'],
    'chat': ['............', '.##########.', '#wwwwwwwwww#', '#w##w###ww#.', '#wwwwwwwwww#', '#w####w##ww#',
             '#wwwwwwwwww#', '.#####ww###.', '.....#w#....', '......#.....', '............', '............'],
    'nube': ['............', '....####....', '..##yyyy##..', '.#yyyyyyyy#.', '#yyyyyyyyyy#', '#yyyyyyyyyy#',
             '.##########.', '.....##.....', '..#..##..#..', '..########..', '............', '............'],
    'estante': ['............', '.##.....##..', '.#w#.r..#w#.', '.#w#.r..#w#.', '.#w#rr..#w#.', '.#w#rr.##w#.',
                '.#w#rr#.#w#.', '.#w#rr..#w#.', '############', '#..........#', '............', '............'],
}
COLORES = {'#': '#000000', 'r': '#C8402B', 'b': '#2E5BBA', 'y': '#F2C200', 'w': '#FFFFFF', 'g': '#2E8B57'}


def icono(nombre, x, y, s):
    partes = []
    for fila, linea in enumerate(ICONOS[nombre]):
        for col, c in enumerate(linea):
            if c != '.':
                partes.append(f'<rect x="{x + col * s}" y="{y + fila * s}" width="{s}" height="{s}" fill="{COLORES[c]}"/>')
    return ''.join(partes)


def tarjeta(archivo, exe, nombre, linea1, linea2, stack, ico):
    w, h = 400, 150
    cuerpo = f'''{ventana(0, 0, w, h, exe)}
<rect x="10" y="30" width="{w - 20}" height="{h - 40}" fill="#FFFFFF"/>
{icono(ico, 20, 42, 5)}
{pixeles(nombre, 92, 44, 3, AZUL)}
{pixeles(linea1, 92, 74, 2, NEGRO)}
{pixeles(linea2, 92, 92, 2, NEGRO)}
<rect x="20" y="114" width="{w - 40}" height="20" fill="#E8E8E8"/>
{pixeles(stack, 26, 121, 1, '#404040', ' transform="scale(1)"')}'''
    guardar(archivo, w, h, cuerpo)


def tarjetas():
    tarjeta('streamer-hub.svg', 'STREAMER_HUB.EXE', 'STREAMER HUB', 'KICK, TWITCH, YOUTUBE', 'AND TIKTOK IN ONE APP.',
            'RUST - TOKIO - OVERLAYS - TTS - AI CHARACTERS', 'chat')
    tarjeta('relay.svg', 'KICK_RELAY.EXE', 'KICK RELAY', "BRIDGE TO KICK'S API,", 'WEB PANEL, AI SUMMARIES.',
            'TYPESCRIPT - CLOUDFLARE - NEXT.JS - CLAUDE API', 'nube')
    tarjeta('castly.svg', 'CASTLY.EXE', 'CASTLY', 'SENDS ANY WEB VIDEO TO', 'YOUR SMART TV.',
            'KOTLIN - COMPOSE - DLNA - CHROMECAST - HLS', 'tv')
    tarjeta('mic-relay.svg', 'MIC_RELAY.EXE', 'MIC RELAY', 'YOUR PHONE AS A MIC,', 'WEBCAM AND PC SPEAKER.',
            'KOTLIN - RUST - AES-GCM - H.264 UP TO 4K', 'mic')
    tarjeta('modshelf.svg', 'MODSHELF.EXE', 'MODSHELF', 'A MOD ORGANIZER FOR', 'THE SIMS 4.',
            'RUST - TAURI - BINARY FORMATS - UNDO', 'estante')


# --- 4. En construcción ------------------------------------------------------------------------------
def construccion():
    w, h = 720, 64
    cuerpo = f'''<pattern id="rayas" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<rect width="20" height="40" fill="#000000"/><rect x="20" width="20" height="40" fill="#F2C200"/></pattern>
<g class="mover"><rect x="-80" width="{w + 160}" height="{h}" fill="url(#rayas)"/></g>
<rect x="110" y="12" width="500" height="40" fill="#F2C200" stroke="#000000" stroke-width="3"/>
{centrado('MY WEBSITE IS UNDER CONSTRUCTION', 360, 22, 2, '#000000')}
<rect class="luz" x="124" y="24" width="14" height="14" fill="#FF3300"/>
<rect class="luz" x="582" y="24" width="14" height="14" fill="#FF3300" style="animation-delay:.5s"/>'''
    estilo = '''.mover{animation:rayas 1.2s linear infinite}
@keyframes rayas{to{transform:translateX(56.57px)}}
.luz{animation:luz 1s steps(1) infinite}
@keyframes luz{50%{opacity:.2}}'''
    guardar('construction.svg', w, h, cuerpo, estilo)


# --- 5. Marquesina -----------------------------------------------------------------------------------
def marquesina():
    w, h = 840, 44
    texto = '*** THANKS FOR VISITING! *** COME BACK SOON *** HANDMADE PIXELS, NO TEMPLATES *** '
    s = 2
    an = ancho(texto, s) + 2 * s
    cuerpo = f'''<rect width="{w}" height="{h}" fill="#000000"/>
<rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="none" stroke="#FFFF00" stroke-width="2" stroke-dasharray="6 4"/>
<g class="m">{pixeles(texto, 0, 15, s, '#00FF66')}{pixeles(texto, an, 15, s, '#00FF66')}{pixeles(texto, 2 * an, 15, s, '#00FF66')}</g>'''
    estilo = f'''.m{{animation:m 14s linear infinite}}
@keyframes m{{to{{transform:translateX(-{an}px)}}}}'''
    guardar('marquee.svg', w, h, cuerpo, estilo)


# --- 6. Botones de 88x31 -----------------------------------------------------------------------------
def boton(archivo, l1, l2, fondo, texto, borde):
    w, h = 88, 31
    cuerpo = f'''<rect width="{w}" height="{h}" fill="{fondo}"/>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="none" stroke="{borde}" stroke-width="2"/>
{centrado(l1, 44, 7, 1, texto)}
{centrado(l2, 44, 17, 1, texto)}'''
    guardar(archivo, w, h, cuerpo)


def botones():
    boton('btn-claude.svg', 'BUILT WITH', 'CLAUDE CODE', '#D97757', '#FFFFFF', '#7A3B26')
    boton('btn-rust.svg', 'RUST', 'POWERED', '#000000', '#F74C00', '#F74C00')
    boton('btn-kotlin.svg', 'KOTLIN', 'INSIDE', '#7F52FF', '#FFFFFF', '#3D2A80')
    boton('btn-ts.svg', 'TYPESCRIPT', 'STRICT MODE', '#3178C6', '#FFFFFF', '#1B4A80')
    boton('btn-800.svg', 'BEST VIEWED', 'AT 800X600', '#C0C0C0', '#000000', '#000080')
    boton('btn-argentina.svg', 'MADE IN', 'ARGENTINA', '#74ACDF', '#FFFFFF', '#F6B40E')


if __name__ == '__main__':
    bienvenida()
    nota()
    tarjetas()
    construccion()
    marquesina()
    botones()
    print('ok:', sorted(os.listdir(SALIDA)))
