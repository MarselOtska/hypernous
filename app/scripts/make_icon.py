"""Render the Hypernous mouse. Run with NumPy and Pillow on macOS."""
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

    # Soft graphite mouse. A fine, seeded nap softens the silhouette.
    noise = np.random.default_rng(42).standard_normal(x.shape).astype('f')
    def velvet(u, v, w, h, power=2, tone=1):
        a, b = (x-u)/w, (y-v)/h
        q = (abs(a)**power+abs(b)**power)**(1/power)
        z = np.sqrt(np.maximum(0,1-q*q))
        light = np.clip(.67*z-.34*a-.59*b,0,1)
        edge = np.exp(-((q-.965)/.06)**2)
        value = (10+tone*54*light**1.8 + edge*(14+12*a) + noise*(3+3*light))
        layer(value[...,None]*[.90,.95,1.08]+[2,3,7],smooth((q-1)*w+.0028*noise))
        return q

    layer([32,26,49],glow(.03,.527,.48,.082)*.8)
    for side in (-1,1):
        u = .407*side
        velvet(u,-.291,.276,.297)
        r = np.hypot((x-u)/.191,(y+.282)/.211)
        layer([22,33,81],smooth((r-1)*.19))
        layer([81,145,250],smooth((r-1)*.19)*glow(u+.04,-.211,.186,.168))
        layer([127,240,255],smooth((r-1)*.19)*glow(u+.076,-.182,.13,.10)*.65)

    # The cheeks taper gently into the crown.
    q=velvet(0,.097,.564+.066*(y-.08),.474,2.38)
    layer([104,119,150],glow(-.154,-.245,.24,.098)*.16*smooth(q-1))
    for side in (-1,1):
        u = side*.231
        layer([255,143,153],glow(side*.366,.241,.084,.046)*.83)
        layer([255,197,187],glow(side*.363,.236,.052,.025)*.52)
        # Recessed eyes with softbox and pin reflections.
        d = np.hypot((x-u)/.119,(y-.092)/.142)
        layer([3,5,11],glow(u,.092,.146,.169)*.8)
        layer([144,151,178],smooth((d-1.07)*.12)*np.clip(.26+3*(y-.1),0,1))
        layer([3,4,9],smooth((d-1)*.12))
        layer([116,128,154],glow(u-.029,.009,.081,.047)*smooth((d-1)*.12)*.77)
        layer([82,101,147],glow(u+.022,.196,.082,.026)*smooth((d-.96)*.12)*.51)
        layer([255,255,255],smooth(np.hypot(x-u+.039,y-.04)-.034))
        layer([255,255,255],smooth(np.hypot(x-u-.052,y-.14)-.013))
    # The voice island follows the arc of the forehead.
    band = np.hypot(np.maximum(abs(x)-.096,0),y+.188)
    layer([124,150,194],smooth(band-.082)*.52)
    layer([7,13,28],smooth(band-.076))
    layer([46,125,225],glow(0,-.185,.126,.055)*.46)
    for i, height in enumerate((.007,.024,.044,.024,.007)):
        bar = np.hypot(x-(i-2)*.048,np.maximum(abs(y+.188)-height,0))
        layer([57,171,255],np.exp(-(bar/.026)**2)*.6)
        layer([161,238,255],smooth(bar-.012))
    # Twin muzzle pads, a smile and a tiny rose nose.
    for side in (-1,1):
        layer([146,144,157],glow(.072*side,.268,.093,.074)*.40)
    smile = np.hypot(abs(x)-.049,y-.274)
    layer([7,6,14],smooth(abs(smile-.05)-.009)*smooth(.283-y))
    nose = np.hypot(x/np.clip(.063-.45*(y-.24),.03,.09),(y-.239)/.044)
    layer([12,7,18],glow(0,.259,.072,.052)*.85)
    layer([193,91,111],smooth((nose-1)*.048))
    layer([255,176,174],glow(-.012,.224,.046,.026)*smooth((nose-1)*.05))
    layer([255,231,224],glow(-.023,.22,.014,.006))
    for side in (-1,1):
        velvet(.32*side,.477,.123,.106,2.4,1.26)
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
