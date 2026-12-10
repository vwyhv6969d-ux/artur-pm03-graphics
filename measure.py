import hashlib, pathlib, shutil, subprocess, tempfile, time
import psutil
from PIL import Image

# Windows, Python 3, psutil и Pillow. Добавьте inkscape.exe в PATH.
with tempfile.TemporaryDirectory(dir=".") as tmp:
    for i in range(1, 4):
        out = pathlib.Path(tmp) / f"run{i}.png"
        start = time.perf_counter()
        proc = subprocess.Popen([shutil.which("inkscape.exe"), "poster.svg",
                                 "--export-width=1800", "-o", str(out)],
                                creationflags=subprocess.CREATE_NO_WINDOW)
        ps = psutil.Process(proc.pid)
        peak = 0
        while proc.poll() is None:
            try:
                peak = max(peak, ps.memory_info().peak_wset)
            except psutil.NoSuchProcess:
                break
            time.sleep(.005)
        code = proc.wait()
        elapsed = time.perf_counter() - start
        with Image.open(out) as img:
            print(i, round(elapsed, 3), round(peak / 1048576, 1), code,
                  img.size, hashlib.sha256(out.read_bytes()).hexdigest())
