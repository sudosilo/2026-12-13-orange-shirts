import sys, time, importlib, cairosvg
from kit import *
m = importlib.import_module(sys.argv[1])
for n in sys.argv[2:]:
    t = time.time(); a, i = getattr(m, n)(); s = a.svg(n, i["bg"]); cairosvg.svg2png(bytestring=s.encode(), write_to=f"/tmp/t-{n}.png", output_width=1000); print(n, [round(v) for v in a.bounds()], len(s) // 1000, "KB", round(time.time() - t, 1), "s")
