"""Builds the mascot's poses, the app icon and the installer's pictures from the drawings in assets/poses.

lemur.svg has the mascot's parts, which the other drawings use. Needs ffmpeg on PATH and Microsoft Edge, which
turns the drawings into pixels. Writes the .rgba files the app reads, yutu.ico and installer/*.png.
Run it from the project folder: python assets/make.py
"""
import os
import pathlib
import shutil
import struct
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
DRAWN = 1600             # side of the drawings
POSE = 256               # side of the poses the app gets, as in mascot.blood
SMALL = 64               # side of the one beside the name, as in main.blood
# What to draw: the drawing and the layers to leave out.
PICTURES = {
    "small": ("stand", ""), "icon": ("icon", ""), "sleep": ("sleep", ""),
    "point": ("point", ".arm, .shut"), "blink": ("point", ".arm, .open"), "arm": ("point", ".body, .open, .shut"),
    "welcome": ("panel", ".finish"), "finish": ("panel", ".welcome"),
}
RAW, PNG = ["rawvideo"], ["image2pipe", "-c:v", "png"]


def ffmpeg(args, data=None):
    return subprocess.run(["ffmpeg", "-v", "error", "-y", *args], input=data, stdout=subprocess.PIPE, check=True).stdout


def scaled(rgba, to, kind):
    raw = ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{DRAWN}x{DRAWN}", "-i", "-"]
    fit = ["-vf", f"premultiply=inplace=1,scale={to}:{to}:flags=lanczos,unpremultiply=inplace=1"]
    return ffmpeg(raw + fit + ["-frames:v", "1", "-pix_fmt", "rgba", "-f", *kind, "-"], rgba)


def drawn(name, hide):
    """The pixels of a drawing, with a clear background."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        shutil.copy("assets/fonts/Inter-SemiBold.ttf", folder + "/inter.ttf")
        svg = open(f"assets/poses/{name}.svg", encoding="utf-8").read()
        svg = svg.replace("<!-- use lemur -->", open("assets/poses/lemur.svg", encoding="utf-8").read())
        svg = svg.replace("</svg>", f"<style>{hide or '.none'} {{ display: none }}</style></svg>")
        open(folder + "/pose.html", "w", encoding="utf-8").write(f"<!doctype html><style>body {{ margin: 0 }}</style>{svg}")
        shot = os.path.join(folder, "pose.png")
        args = [EDGE, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={folder}/profile",
                "--hide-scrollbars", "--default-background-color=00000000", f"--window-size={DRAWN},{DRAWN}",
                f"--screenshot={shot}", pathlib.Path(folder, "pose.html").as_uri()]
        # Edge can take long to close after the picture is ready, or never do it, so this doesn't wait for that.
        edge = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            size, end = -1, time.time() + 45
            while size <= 0 or size != (os.path.getsize(shot) if os.path.exists(shot) else 0):
                if time.time() > end:
                    raise TimeoutError(f"Edge didn't draw {name}")
                size = os.path.getsize(shot) if os.path.exists(shot) else 0
                time.sleep(0.4)
        finally:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(edge.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return ffmpeg(["-i", shot, "-f", "rawvideo", "-pix_fmt", "rgba", "-"])


def installer(got):
    """The pictures of the installer, in the sizes Windows uses from 100% to 250%. The last screen shrinks its only one."""
    for name, sizes in (("welcome", (100, 125, 150, 200, 250)), ("finish", (250,))):
        for percent in sizes:
            w, h = 164 * percent // 100, 314 * percent // 100
            open(f"installer/{name}-{percent}.png", "wb").write(ffmpeg(
                ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{DRAWN}x{DRAWN}", "-i", "-", "-vf",
                 f"crop=820:1570:0:0,scale={w}:{h}:flags=lanczos", "-frames:v", "1", "-pix_fmt", "rgb24", "-f", *PNG, "-"], got[name]))
    open("installer/sleep.png", "wb").write(scaled(got["sleep"], 480, PNG))


def icon(rgba):
    pages = [(n, scaled(rgba, n, PNG)) for n in (16, 24, 32, 48, 64, 128, 256)]
    at, index, data = 6 + 16 * len(pages), b"", b""
    for n, png in pages:
        index += struct.pack("<BBBBHHII", n % 256, n % 256, 0, 0, 1, 32, len(png), at + len(data))
        data += png
    open("assets/yutu.ico", "wb").write(struct.pack("<HHH", 0, 1, len(pages)) + index + data)


def main():
    with ThreadPoolExecutor(3) as pool:
        got = dict(zip(PICTURES, pool.map(lambda p: drawn(*p), PICTURES.values())))
    open("assets/lemur-small.rgba", "wb").write(scaled(got["small"], SMALL, RAW))
    for name in ("point", "blink", "arm", "sleep"):
        open(f"assets/{name}.rgba", "wb").write(scaled(got[name], POSE, RAW))
    installer(got)
    icon(got["icon"])


if __name__ == "__main__":
    main()
