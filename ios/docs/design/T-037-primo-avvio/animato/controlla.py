"""Controlli del video (T-037, secondo giro).

  python controlla.py distinti video.mp4         quanti fotogrammi, quanti uguali al precedente, fps dichiarati
  python controlla.py foglio video.mp4 a b passo uscita.png [x0 y0 x1 y1]   fotogrammi a..b in griglia (ritaglio)
  python controlla.py scatti video.mp4           le differenze piu' grandi tra fotogrammi vicini (salti)
"""
import subprocess, sys, json
import numpy as np
from PIL import Image


def info(v):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=width,height,r_frame_rate,avg_frame_rate,nb_read_frames,codec_name", "-of", "json", v],
                       capture_output=True, text=True).stdout
    return json.loads(o)["streams"][0]


def fotogrammi(v, w, h, scala=4):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", "scale=%d:%d" % (w // scala, h // scala), "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = (w // scala) * (h // scala) * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h // scala, w // scala, 3)


if __name__ == "__main__":
    cmd, v = sys.argv[1], sys.argv[2]
    s = info(v)
    w, h = s["width"], s["height"]
    if cmd == "distinti":
        prev, uguali, tot, diffs = None, 0, 0, []
        for f in fotogrammi(v, w, h, 2):
            if prev is not None:
                d = np.abs(f.astype(np.int16) - prev).mean()
                diffs.append(d)
                if d < 0.01:
                    uguali += 1
            prev = f.astype(np.int16)
            tot += 1
        print(s)
        print("fotogrammi", tot, "uguali al precedente", uguali, "durata %.2f s" % (tot / 60.0))
    elif cmd == "scatti":
        prev, diffs = None, []
        for f in fotogrammi(v, w, h, 2):
            f = f.astype(np.int16)
            if prev is not None:
                diffs.append(np.abs(f - prev).mean())
            prev = f
        d = np.array(diffs)
        rapporto = d[1:-1] / np.maximum(1e-3, (d[:-2] + d[2:]) / 2)
        for i in np.argsort(-rapporto)[:15]:
            print("fotogramma %d: diff %.2f, vicini %.2f %.2f (x%.1f)" % (i + 2, d[i + 1], d[i], d[i + 2], rapporto[i]))
    elif cmd == "foglio":
        a, b, passo, out = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        box = [int(x) for x in sys.argv[7:11]] if len(sys.argv) > 10 else [0, 0, w, h]
        tiles = []
        for i, f in enumerate(fotogrammi(v, w, h, 1)):
            if i > b:
                break
            if i >= a and (i - a) % passo == 0:
                im = Image.fromarray(f).crop(box)
                tiles.append((i, im))
        tw, th = tiles[0][1].size
        cols = min(8, len(tiles))
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th), "white")
        from PIL import ImageDraw
        for k, (i, im) in enumerate(tiles):
            sheet.paste(im, ((k % cols) * tw, (k // cols) * th))
            ImageDraw.Draw(sheet).text(((k % cols) * tw + 4, (k // cols) * th + 4), str(i), fill=(200, 0, 0))
        sheet.save(out)
