from PIL import Image, ImageDraw, ImageFont
# Requiere la Schola en TTF: convertir fonts/*.woff2 con fontTools. Correr desde la raíz del repo.
W, H, M = 1080, 1350, 96
TELA, HUESO, SUAVE = (45, 69, 53), (235, 232, 223), (183, 191, 176)
F = 'fonts/schola-'
def fnt(t, it=False): return ImageFont.truetype(F + ('italic' if it else 'regular') + '.ttf', max(t, 36))
def fondo():
    im = Image.new('RGB', (W, H), TELA)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(0, H, 3): d.line([(0, y), (W, y)], fill=(0, 0, 0, 13) if y % 6 else (255, 255, 255, 13))
    for x in range(0, W, 3): d.line([(x, 0), (x, H)], fill=(0, 0, 0, 13) if x % 6 else (255, 255, 255, 13))
    im.paste(ov, (0, 0), ov); return im, ImageDraw.Draw(im)
def txt(d, t, x, y, tam, col, it=False, der=False):
    f = fnt(tam, it)
    if der: x = W - M - d.textlength(t, font=f)
    d.text((x, y), t, font=f, fill=col, anchor='ls')
def parr(d, t, x, y, ancho, tam, inter, col, it=False):
    f = fnt(tam, it); lin, out = '', []
    for p in t.split(' '):
        pr = (lin + ' ' + p).strip()
        if d.textlength(pr, font=f) > ancho and lin: out.append(lin); lin = p
        else: lin = pr
    out.append(lin)
    for i, l in enumerate(out): d.text((x, y + i * inter), l, font=f, fill=col, anchor='ls')
    return y + (len(out) - 1) * inter
def marco(d):
    txt(d, 'Palabra de taller n.º 7', M, 130, 36, SUAVE)
    txt(d, 'soydemadera.com', M, 1270, 36, SUAVE); txt(d, 'Diciembre 2026', 0, 1270, 36, SUAVE, der=True)
def filete(d, y): d.rectangle([M, y, M + 140, y + 2], fill=(140, 152, 140))
def bloque(titulo, cuerpos, y0=310):
    im, d = fondo(); marco(d)
    y = parr(d, titulo, M, y0, W - 2 * M, 72, 86, HUESO)
    filete(d, y + 60); y += 160
    for t, tam, col in cuerpos:
        y = parr(d, t, M, y, W - 2 * M, tam, round(tam * 1.38), col) + round(tam * 1.9)
    return im, d, y

L = []
im, d = fondo(); marco(d)
txt(d, 'Pendiente', M, 500, 140, HUESO); txt(d, 'de fibra', M, 640, 140, HUESO)
txt(d, 'slope of grain · se pronuncia «slóup ov gréin»', M, 730, 40, SUAVE, it=True)
filete(d, 800)
parr(d, 'Cuánto se aparta la fibra del largo de la pieza. Una tabla puede verse sana y perder buena parte de su resistencia por esto.', M, 910, W - 2 * M, 46, 64, HUESO)
L.append(im)

L.append(bloque('Cómo se expresa', [
    ('Como una proporción: cuánto se corre la fibra hacia un costado por cada tanto de largo.', 42, HUESO),
    ('«1 en 12» quiere decir que la fibra se desvía 1 cm cada 12 cm de largo. Cuanto más grande el segundo número, más recta es la fibra.', 40, SUAVE)])[0])

L.append(bloque('Cómo se mide', [
    ('Siguiendo la fibra, no los anillos. El dibujo de la cara puede ir en una dirección y la fibra en otra.', 42, HUESO),
    ('Se pasa una punta de trazar que se deja llevar por la fibra, o un marcador de fieltro que corre a lo largo de ella, y se mide cuánto se aparta la línea del canto.', 40, SUAVE),
    ('Fuente: R. Bruce Hoadley, Understanding Wood, cap.\u00a04.', 36, SUAVE)])[0])

im, d = fondo(); marco(d)
y = parr(d, 'Cuánto resiste', M, 310, W - 2 * M, 72, 86, HUESO); filete(d, y + 60)
cols = [M, 470, 760]; y = y + 170
for c, t in zip(cols, ['Pendiente', 'Flexión', 'Golpe']): txt(d, t, c, y, 38, SUAVE)
y += 20; d.line([(M, y), (W - M, y)], fill=(140, 152, 140), width=2); y += 72
for fila in [('Recta', '100 %', '100 %'), ('1 en 25', '96 %', '95 %'), ('1 en 15', '89 %', '81 %'), ('1 en 10', '81 %', '62 %'), ('1 en 5', '55 %', '36 %')]:
    for c, t in zip(cols, fila): txt(d, t, c, y, 44, HUESO)
    y += 72
parr(d, 'A lo largo, en compresión, casi no cambia: 99 % con 1 en 10. Fuente: Wood Handbook, Forest Products Laboratory (EE. UU.).', M, y + 40, W - 2 * M, 36, 50, SUAVE)
L.append(im)

L.append(bloque('En el banco', [
    ('Para patas, travesaños, mangos y piezas para curvar, buscá fibra recta: son las que más castiga un golpe o una flexión.', 40, HUESO),
    ('Al despiezar, alineá la pieza con la fibra y no con el canto de la tabla. Junto con los nudos, es lo primero que mira la clasificación de madera estructural.', 40, HUESO),
    ('Pendiente de fibra y fibra cruzada, en el diccionario de soydemadera.com.', 38, SUAVE)])[0])

for i, im in enumerate(L, 1): im.save(f'palabra7-{i}.jpg', quality=92)
print('ok')
