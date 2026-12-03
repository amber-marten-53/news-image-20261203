"""Draw the original editorial illustration. Build tool only; main.ts needs no Pillow."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
S = 3
INK = '#172c37'
MUTED = '#49616a'
PAPER = '#f6f1e6'
RED = '#b4382e'
SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
SANS = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
REGULAR = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'


def font(size, family=SANS):
    return ImageFont.truetype(family, round(size * S))


def box(coords):
    return tuple(round(v * S) for v in coords)


class Canvas:
    def __init__(self, width, height, background):
        self.image = Image.new('RGB', (width * S, height * S), background)
        self.d = ImageDraw.Draw(self.image)

    def rect(self, coords, fill, outline=None, width=1):
        self.d.rectangle(box(coords), fill, outline, round(width * S))

    def ellipse(self, coords, fill, outline=None, width=1):
        self.d.ellipse(box(coords), fill, outline, round(width * S))

    def poly(self, points, fill, outline=None, width=1):
        self.d.polygon([(round(x*S), round(y*S)) for x, y in points], fill)
        if outline:
            self.line(points + [points[0]], outline, width)

    def line(self, points, fill, width=2):
        self.d.line([(round(x*S), round(y*S)) for x, y in points], fill, round(width*S), joint='curve')

    def text(self, xy, text, size, color=INK, family=SANS, max_width=None, anchor='lt'):
        f = font(size, family)
        if max_width:
            while self.d.textlength(text, font=f) > max_width*S:
                size -= 0.5
                f = font(size, family)
        self.d.text((round(xy[0]*S), round(xy[1]*S)), text, font=f, fill=color, anchor=anchor)
        return size

    def paste(self, other, xy):
        self.image.paste(other.image, (round(xy[0]*S), round(xy[1]*S)))


def card(background, region, number, accent):
    c = Canvas(466, 374, background)
    c.rect((0, 0, 466, 4), accent)
    c.text((19, 19), region, 32, accent, max_width=397)
    c.text((447, 19), number, 24, accent, anchor='rt')
    return c


def climate():
    c = card('#e4eeea', 'WORLD / CLIMATE', '01', '#246d70')
    c.ellipse((105, 64, 306, 254), '#85b7bd', INK, 3)
    # Curved graticule and deliberately simplified Americas: a conceptual globe.
    for x in [153, 188, 224, 259]:
        c.d.arc(box((x-40, 66, x+58, 251)), 90, 270, fill='#4b8791', width=2*S)
    c.d.arc(box((106, 100, 306, 188)), 0, 360, fill='#4b8791', width=2*S)
    c.d.arc(box((109, 143, 303, 218)), 0, 360, fill='#4b8791', width=2*S)
    c.poly([(129,107),(150,84),(183,83),(197,101),(188,117),(206,129),(193,149),(175,150),(167,164),(152,150),(150,129),(135,127)], '#e6dcad', INK, 1)
    c.poly([(191,157),(213,154),(236,175),(230,196),(218,212),(211,240),(200,222),(201,199),(187,179)], '#e6dcad', INK, 1)
    # The warm equatorial Pacific, without an invented numeric temperature.
    c.line([(114,161),(134,152),(155,157),(175,152),(193,161)], '#c14430', 17)
    c.line([(116,163),(135,157),(156,162),(175,157),(189,163)], '#ef9a56', 6)
    c.rect((345, 92, 364, 206), PAPER, INK, 3)
    c.ellipse((338, 188, 372, 222), RED, INK, 3)
    c.rect((351, 123, 358, 203), RED)
    for y in [105,124,143,162]:
        c.line([(366,y),(379,y)], INK, 2)
    c.line([(83,205),(94,211),(105,205)], '#246d70', 3)
    c.line([(77,225),(89,231),(101,225)], '#246d70', 3)
    c.text((20, 265), 'Record El Niño', 49, max_width=427)
    c.text((20, 321), 'UN: peak still ahead', 34, max_width=427)
    return c


def kyiv():
    c = card('#e9e8e2', 'UKRAINE / WAR', '02', '#526777')
    # Smoke and a fractured shopping-centre facade. No gore or invented scene photo.
    for coords, fill in [((258,73,320,136),'#bbc1c0'),((295,63,354,130),'#c4c9c5'),((319,91,372,153),'#a7b1b1'),((270,107,350,176),'#87989c')]:
        c.ellipse(coords, fill)
    c.rect((63, 135, 395, 228), '#b6bfc0', INK, 3)
    c.poly([(63,135),(63,120),(284,120),(304,141),(330,130),(350,146),(371,134),(395,135)], '#82949b', INK, 3)
    c.rect((78,149,261,164), '#f3efe5')
    c.text((87, 150), 'SHOPPING CENTRE', 15, max_width=172)
    for x in [78,119,160,201,242]:
        c.rect((x,176,x+27,215), '#5b747d', INK, 1)
        c.line([(x+4,178),(x+23,211)], '#a4c4cb', 2)
    c.poly([(289,141),(306,166),(297,180),(321,192),(307,228),(355,228),(347,210),(363,190),(335,172),(344,153),(324,158),(309,143)], '#41545d')
    c.line([(52,230),(402,230)], INK, 3)
    for x, y in [(275,231),(296,236),(326,231),(351,233),(378,231)]:
        c.poly([(x,y),(x+10,y-8),(x+20,y+3)], '#6f8085')
    c.line([(89,130),(89,74)], INK, 3)
    c.rect((91,74,145,90), '#487ba2')
    c.rect((91,90,145,106), '#edc95b')
    c.text((20, 265), 'Kyiv mall struck', 49, max_width=427)
    c.text((20, 321), 'Russian drone attack', 34, max_width=427)
    return c


def india():
    c = card('#f1e8d9', 'INDIA / DEMOCRACY', '03', '#9b632c')
    # Stylised Indian Parliament and an enlarged semicircle of legislative seats.
    c.line([(240,109),(240,62)], INK, 3)
    c.rect((242,63,289,73), '#df8b45')
    c.rect((242,73,289,83), PAPER)
    c.ellipse((262,75,268,81), None, '#3c638b', 1)
    c.rect((242,83,289,93), '#4f8163')
    c.poly([(119,146),(239,100),(362,146),(340,177),(140,177)], '#d5b786', INK, 3)
    c.poly([(119,146),(239,115),(362,146),(239,156)], '#eee0bd', INK, 2)
    c.rect((141,155,339,185), '#bc925c', INK, 2)
    for x in range(154,331,22):
        c.rect((x,160,x+7,180), '#f7ebcf')
    c.line([(125,190),(353,190)], INK, 3)
    for ring, count in [(74,9),(103,13),(132,17)]:
        for i in range(count):
            theta=math.pi + math.pi * i/(count-1)
            x=239+ring*math.cos(theta)
            y=247+ring*0.32*math.sin(theta)
            c.rect((x-5,y-4,x+5,y+4), '#4d7770' if i%3 else '#c47d3d')
    c.text((20, 265), 'More seats for MPs', 48, max_width=427)
    c.text((20, 321), 'Upper house passes plan', 32, max_width=427)
    return c


def nvidia():
    c = card('#e5e9e4', 'USA / TECHNOLOGY', '04', '#456943')
    # Original chip and Senate microphones; no company logo or implied personal guilt.
    c.rect((157,83,306,222), '#233b37', INK, 3)
    c.rect((176,102,287,202), '#679966', '#a3c194', 3)
    for x in range(171,299,18):
        c.line([(x,70),(x,83)], '#566f65', 5)
        c.line([(x,223),(x,236)], '#566f65', 5)
    for y in range(97,216,18):
        c.line([(144,y),(157,y)], '#566f65', 5)
        c.line([(307,y),(320,y)], '#566f65', 5)
    c.text((232,151), 'AI', 56, PAPER, anchor='mm')
    c.line([(95,235),(96,172),(125,141)], INK, 5)
    c.ellipse((116,128,138,150), INK)
    c.line([(367,235),(367,172),(338,141)], INK, 5)
    c.ellipse((326,128,348,150), INK)
    c.rect((75,238,390,246), '#8eaa8a')
    # Senate chamber motif behind the microphones.
    c.d.arc(box((69,68,393,238)), 188, 350, fill='#9eaea1', width=3*S)
    c.text((20, 265), 'Chip smuggling', 49, max_width=427)
    c.text((20, 321), 'Nvidia CEO in U.S. Senate', 31.5, max_width=427)
    return c


def main():
    page = Canvas(1024,1024,PAPER)
    page.rect((34,31,94,38),RED)
    page.text((110,22),'WORLD BRIEFING',32,RED)
    page.text((990,25),'THURSDAY',26,INK,anchor='rt')
    page.text((512,72),'3 December 2026',83,family=SERIF,anchor='mt',max_width=958)
    page.line([(34,172),(990,172)],INK,3)
    page.paste(climate(),(34,194))
    page.paste(kyiv(),(524,194))
    page.paste(india(),(34,592))
    page.paste(nvidia(),(524,592))
    page.line([(34,988),(990,988)],INK,2)
    page.text((512,1000),'CLIMATE  /  CONFLICT  /  DEMOCRACY  /  TECHNOLOGY',18.5,MUTED,anchor='mt')
    image = page.image.resize((1024,1024),Image.Resampling.LANCZOS)
    image.save(ROOT/'entry.png',optimize=True,compress_level=9)
    evidence=ROOT/'evidence'
    evidence.mkdir(exist_ok=True)
    image.resize((300,300),Image.Resampling.LANCZOS).save(evidence/'preview-300.png',optimize=True)
    print(f'Wrote {ROOT / "entry.png"} ({(ROOT / "entry.png").stat().st_size:,} bytes)')


if __name__ == '__main__':
    main()
