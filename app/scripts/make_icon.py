"""Render the Hypernous glass eye. Run with NumPy and Pillow on macOS."""
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from PIL import Image


def render():
    y, x = (np.indices((1024, 1024), dtype=np.float32) - 511.5) / 512
    rgb = np.zeros((*x.shape, 3), dtype=np.float32)

    def smooth(d):
        return np.clip(.5 - d * 512, 0, 1)

    def layer(color, mask):
        a = np.clip(mask, 0, 1)[..., None]
        rgb[:] = rgb * (1 - a) + a * color

    def glow(u, v, w, h):
        return np.exp(-((x-u)/w)**2 - ((y-v)/h)**2)

    # A softly bevelled porcelain tile and recessed contact shadow.
    tile = (abs(x)**4.6 + abs(y)**4.6)**(1/4.6) - .814
    layer([164, 185, 225], 1 + x*0)
    layer([245, 251, 255], .55 - .53*y - .24*x)
    layer([126, 145, 209], glow(.62,.67,.68,.57)*.65)
    layer([255, 255, 255], np.exp(-((tile+.014)/.016)**2)*(.51-.56*y))
    layer([45, 54, 113], glow(.04,.391,.50,.124)*.67)
    layer([21, 28, 72], glow(.02,.356,.41,.057)*.83)

    # Rounded glass island with a directional rim and a curved reflection.
    u = np.maximum(abs(x)-.278, 0)
    r = np.hypot(u, y)
    shell = smooth(r-.357)
    layer([6, 9, 21], shell)
    layer([65, 77, 106], shell*glow(-.28,-.35,.61,.21))
    layer([92, 113, 190], shell*glow(.51,.28,.26,.11)*.62)
    layer([171, 209, 255], shell*np.exp(-((r-.346)/.009)**2)*(.26-.60*y-.24*x))
    layer([255,255,255], shell*glow(-.41,-.296,.17,.027)*.63)
    layer([69, 95, 159], shell*glow(-.40,.17,.25,.13)*.24)
    layer([4,8,18], smooth(r-.298)*.51)

    # Sapphire iris, radial fibres, dark limbal ring and glass catchlights.
    d = np.hypot(x,y)
    t = np.arctan2(y,x)
    layer([5,12,24], smooth(d-.326))
    layer([130,165,216], smooth(d-.314)*(.56+.8*y))
    layer([10,24,57], smooth(d-.301))
    iris = smooth(d-.283)
    layer([26,80,209], iris)
    layer([70,220,255], iris*(.52+1.9*y))
    layer([106,70,226], iris*glow(.18,-.135,.19,.15)*.79)
    fibres = np.sin(102*t+np.sin(43*t)*4+d*20)*np.cos(61*t-8*d)
    layer([182,248,255], iris*(.22+.16*fibres)*np.exp(-((d-.212)/.053)**2))
    layer([116,246,255], iris*np.exp(-((d-.271)/.012)**2)*.75)
    layer([2,10,35], iris*np.exp(-((d-.16)/.032)**2)*.86)
    pupil = np.hypot(x+.012,y+.015)
    layer([3,6,19],smooth(pupil-.162))
    layer([53,75,124],glow(-.055,-.119,.155,.067)*.53)
    layer([218,249,255],glow(-.116,-.143,.085,.081)*.53)
    layer([255,255,255],smooth(np.hypot(x+.111,y+.136)-.051))
    layer([255,255,255],smooth(np.hypot(x+.028,y+.191)-.018))
    layer([230,254,255],glow(.123,.193,.055,.022)*.83)
    return Image.fromarray(np.dstack((rgb,255*smooth(tile))).clip(0,255).astype('uint8'))


if __name__ == '__main__':
    app = Path(__file__).resolve().parents[1]
    icon = render()
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)/'Hypernous.iconset'
        folder.mkdir()
        for size in (16,32,128,256,512):
            for scale, suffix in ((1,''),(2,'@2x')):
                icon.resize((size*scale,)*2, Image.Resampling.LANCZOS).save(
                    folder/f'icon_{size}x{size}{suffix}.png')
        subprocess.run(['iconutil','-c','icns',str(folder),'-o',str(app/'Resources/Hypernous.icns')],check=True)
    icon.save(app.parent/'Hypernous-Mac.png')
