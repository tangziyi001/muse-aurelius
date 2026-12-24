import sys, numpy as np
from PIL import Image, ImageEnhance, ImageDraw

def process(src, dst_std, dst_bright):
    im = Image.open(src).convert('RGB')
    im = im.resize((2340, 5064), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.88)
    im = ImageEnhance.Contrast(im).enhance(0.99)
    a = np.asarray(im).astype(np.float32)
    # vignette
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x - w/2)/(w*0.75))**2 + ((y - h/2)/(h*0.75))**2)
    v = np.clip(1 - 0.16*np.clip(d-0.55, 0, None)**2, 0.82, 1.0)
    a *= v[..., None]
    # grain
    rng = np.random.default_rng(42)
    a += rng.normal(0, 4.5, a.shape[:2])[..., None]
    std = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    std.save(dst_std)
    bright = ImageEnhance.Brightness(std).enhance(1.38)
    bright = ImageEnhance.Color(bright).enhance(0.97)
    bright.save(dst_bright)
    print(dst_std, 'mean', round(float(np.asarray(std.convert('L')).mean()), 1),
          '| bright mean', round(float(np.asarray(bright.convert('L')).mean()), 1))

if __name__ == '__main__':
    process(sys.argv[1], sys.argv[2], sys.argv[3])
