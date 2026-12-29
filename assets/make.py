"""Builds the mascot, its poses, the app icon and the installer's pictures from docs/991847517959016351.jpg.

Needs ffmpeg on PATH and Microsoft Edge, which draws the poses in assets/poses.

Writes the raw pixels the app reads (lemur-small, point, blink, arm and sleep .rgba), lemur-cut.png, which
the poses use, and yutu.ico.
Run it from the project folder: python assets/make.py
"""
import os
import pathlib
import shutil
import struct
import subprocess
import tempfile
import time
from collections import deque

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SOURCE, W, H = "docs/991847517959016351.jpg", 675, 1200
BODY = (142, 402, 416)   # left, top, side of the square around the whole lemur
HEAD = (206, 384, 330)   # the same around the head
GAP = (296, 698)         # backdrop seen between the tail and the body
POSE = 256               # side of the images the app gets, as in mascot.blood
POSES = [("point", "point", ".arm, .shut"), ("blink", "point", ".arm, .open"),
         ("arm", "point", ".body, .open, .shut"), ("sleep", "sleep", "")]
DRAWN = 1600             # side of the poses in assets/poses
CORAL = (239, 68, 68)


def ffmpeg(args, data=None):
    return subprocess.run(["ffmpeg", "-v", "error", "-y", *args], input=data, stdout=subprocess.PIPE, check=True).stdout


def cut_out(rgb):
    """Clears the flat backdrop reached from the edges, so the belly, which has the same color, stays."""
    back = rgb[:3]
    clear = bytearray(W * H)
    todo = deque([0, GAP[1] * W + GAP[0]])
    for i in todo:
        clear[i] = 1
    while todo:
        i = todo.popleft()
        x = i % W
        for j in (i - 1 if x else -1, i + 1 if x < W - 1 else -1, i - W, i + W):
            if 0 <= j < W * H and not clear[j] and all(abs(rgb[3 * j + c] - back[c]) <= 12 for c in range(3)):
                clear[j] = 1
                todo.append(j)
    # The picture has a white glow around the lemur that shows on a dark window.
    for _ in range(3):
        glow = [i for i in range(W, W * H - W) if not clear[i] and min(rgb[3 * i:3 * i + 3]) > 205
                and (clear[i - 1] or clear[i + 1] or clear[i - W] or clear[i + W])]
        for i in glow:
            clear[i] = 1
    out = bytearray()
    for i in range(W * H):
        out += rgb[3 * i:3 * i + 3] + (b"\0" if clear[i] else b"\xff")
    return bytes(out)


def square(rgba, box):
    left, top, side = box
    return b"".join(rgba[4 * (y * W + left):4 * (y * W + left + side)] for y in range(top, top + side))


def scaled(rgba, side, to, kind):
    raw = ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{side}x{side}", "-i", "-"]
    fit = ["-vf", f"premultiply=inplace=1,scale={to}:{to}:flags=lanczos,unpremultiply=inplace=1"]
    return ffmpeg(raw + fit + ["-frames:v", "1", "-pix_fmt", "rgba", "-f", *kind, "-"], rgba)


def drawn(name, hide="", pictures={}):
    """Renders a drawing from assets/poses with a clear background. `pictures` are PNG files it can use."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        shutil.copy("assets/lemur-cut.png", folder + "/cut.png")
        shutil.copy("assets/fonts/Inter-SemiBold.ttf", folder + "/inter.ttf")
        for file, png in pictures.items():
            open(f"{folder}/{file}.png", "wb").write(png)
        svg = open(f"assets/poses/{name}.svg", encoding="utf-8").read()
        svg = svg.replace("</svg>", f"<style>{hide or '.none'} {{ display: none }}</style></svg>")
        open(folder + "/pose.html", "w", encoding="utf-8").write(f"<!doctype html><style>body {{ margin: 0 }}</style>{svg}")
        shot = os.path.join(folder, "pose.png")
        args = [EDGE, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={folder}/profile",
                "--hide-scrollbars", "--default-background-color=00000000", f"--window-size={DRAWN},{DRAWN}",
                f"--screenshot={shot}", pathlib.Path(folder, "pose.html").as_uri()]
        # Edge can take long to close after the picture is ready, or never do it, so this doesn't wait for that.
        edge = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            size, end = -1, time.time() + 30
            while size <= 0 or size != (os.path.getsize(shot) if os.path.exists(shot) else 0):
                if time.time() > end:
                    raise TimeoutError(f"Edge didn't draw {name}")
                size = os.path.getsize(shot) if os.path.exists(shot) else 0
                time.sleep(0.4)
        finally:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(edge.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return ffmpeg(["-i", shot, "-f", "rawvideo", "-pix_fmt", "rgba", "-"])


RAW, PNG = ["rawvideo"], ["image2pipe", "-c:v", "png"]


def installer(poses):
    """The pictures of the installer, in the sizes Windows uses from 100% to 250%. The last screen shrinks its only one."""
    whole = {name: scaled(rgba, DRAWN, DRAWN, PNG) for name, rgba in poses.items()}
    for name, hide, sizes in (("welcome", ".finish", (100, 125, 150, 200, 250)), ("finish", ".welcome", (250,))):
        panel = drawn("panel", hide, whole)
        for percent in sizes:
            w, h = 164 * percent // 100, 314 * percent // 100
            open(f"installer/{name}-{percent}.png", "wb").write(ffmpeg(
                ["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{DRAWN}x{DRAWN}", "-i", "-", "-vf",
                 f"crop=820:1570:0:0,scale={w}:{h}:flags=lanczos", "-frames:v", "1", "-pix_fmt", "rgb24", "-f", *PNG, "-"], panel))
    open("installer/sleep.png", "wb").write(scaled(poses["sleep"], DRAWN, 480, PNG))


def on_tile(head, side):
    """The head on a coral tile with round corners."""
    size, off, r = 400, (400 - side) // 2, 92
    out = bytearray()
    for y in range(size):
        for x in range(size):
            dx, dy = max(r - x, x - (size - 1 - r), 0), max(r - y, y - (size - 1 - r), 0)
            inside = dx * dx + dy * dy <= r * r
            hx, hy = x - off, y - off - 6
            if inside and 0 <= hx < side and 0 <= hy < side and head[4 * (hy * side + hx) + 3]:
                out += head[4 * (hy * side + hx):][:4]
            else:
                out += bytes(CORAL) + (b"\xff" if inside else b"\0")
    return bytes(out), size


def main():
    rgba = cut_out(ffmpeg(["-i", SOURCE, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]))
    body = square(rgba, BODY)
    open("assets/lemur-small.rgba", "wb").write(scaled(body, BODY[2], 64, RAW))
    open("assets/lemur-cut.png", "wb").write(
        ffmpeg(["-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-i", "-", "-frames:v", "1", "-f", *PNG, "-"], rgba))
    poses = {file: drawn(pose, hide) for file, pose, hide in POSES}
    for file, pose in poses.items():
        open(f"assets/{file}.rgba", "wb").write(scaled(pose, DRAWN, POSE, RAW))
    installer(poses)
    tile, size = on_tile(square(rgba, HEAD), HEAD[2])
    pages = [(n, scaled(tile, size, n, PNG)) for n in (16, 24, 32, 48, 64, 128, 256)]
    at, index, data = 6 + 16 * len(pages), b"", b""
    for n, png in pages:
        index += struct.pack("<BBBBHHII", n % 256, n % 256, 0, 0, 1, 32, len(png), at + len(data))
        data += png
    open("assets/yutu.ico", "wb").write(struct.pack("<HHH", 0, 1, len(pages)) + index + data)


if __name__ == "__main__":
    main()
