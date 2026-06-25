# Создание собственных тайлов

Определение номера тайла по координатам и наоборот:
```
import math
def lon2tile(lon, zoom):
    return math.floor((lon + 180) / 360 * math.pow(2, zoom))

def lat2tile(lat, zoom):
    latRad = lat * math.pi / 180;
    return math.floor((1 - math.log(math.tan(latRad) + 1 / math.cos(latRad)) / math.pi) / 2 * math.pow(2, zoom))

def tile2latlon(xtile, ytile, zoom):
  n = 2.0 ** zoom
  lon_deg = xtile / n * 360.0 - 180.0
  lat_rad = math.atan(math.sinh(math.pi * (1 - 2 * ytile / n)))
  lat_deg = math.degrees(lat_rad)
  return (lat_deg, lon_deg)

tileX = lon2tile(longitude=0, zoom=24)
tileY = lat2tile(latitude=0, zoom=24)
lat,lon = tile2latlon(x, y, zoom)
```
https://wiki.openstreetmap.org/wiki/Zoom_levels

скорректировать угол карты по северу:
```
gm import здание на картах google
gimp: Инструменты -> Измеритель
convert -rotate $[360-8] schema.png schema-north_oriented.png
```

скорректировать масштаб:
```
convert -resize '154%' schema-north_oriented.png schema-north_oriented-resized.png
```

разбить получившееся изображение на плитку и растянуть подрезанные края:
```
convert -crop 256x256 schema-north_oriented-resized.png +adjoin out-%03d.png
find . -type f -name 'out-*' | xargs -I 'img' convert -extent 256x256 'img' 'img'
```

в f12-консоли браузера определить номера тайлов на нужном масштабе
```
z=24
y0=8388608
x0=8388608
```
определить пропорции исходного изображения (X,Y): `identify schema-north_oriented-resized.png`

определить соотношение сторон (r): X/Y

определить количество плиток (c): `l out-* | wc -l`

что бы определить количество тайлов по горизонтали (x) и вертикали (y) нужно решить простую систему уравнений:

x/y = r   - соотношение сторон разрезанного изображения неизменно

x*y = c   - количество плиток

полученную геометрю нужно разложить по структуре папок:
```
for y in `seq $y0 $[y0+y-1]`; do
  for x in `seq $x0 $[x0+x-1]`; do
    mkdir -p $z/$x
    mv $(ls --color=never -1 out-*.png | head -n 1) $z/$x/$y.png
  done
done
```
