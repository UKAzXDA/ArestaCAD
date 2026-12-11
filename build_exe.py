import math
import os
import subprocess
import sys

REQUIRED_FILES = [
    "app.py",
    "ArestaCAD-v1.0.0.html",
    "Engine.js",
    "Geradores.js",
]


def ensure_ico(cwd: str) -> str | None:
    ico_path = os.path.join(cwd, "arestacad.ico")
    png_path = os.path.join(cwd, "arestacad.png")

    try:
        from PIL import Image, ImageDraw
    except ImportError:
        if os.path.exists(ico_path):
            return ico_path
        print("Aviso: instale 'pillow' (pip install pillow) para gerar o ícone .ico.")
        return None

    sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (24, 24), (16, 16)]

    # Sempre atualiza o .ico a partir do arestacad.png se ele existir na pasta
    if os.path.exists(png_path):
        img = Image.open(png_path).convert("RGBA")
        img.save(ico_path, format="ICO", sizes=sizes)
        print("Ícone arestacad.ico atualizado a partir de arestacad.png.")
        return ico_path

    if os.path.exists(ico_path):
        return ico_path

    # Gera o ícone vetorial sem fundo (faces Amarelo, Vermelho, Verde e meio Branco)
    S = 1024
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy, rad = S / 2, S / 2, S * 0.45
    pts = [
        (cx + rad * math.cos(math.radians(-90 + k * 60)), cy + rad * math.sin(math.radians(-90 + k * 60)))
        for k in range(6)
    ]
    top, tr, br, bot, bl, tl = pts
    center = (cx, cy)

    draw.polygon([top, tr, center, tl], fill=(250, 204, 21, 255))
    draw.polygon([tl, center, bot, bl], fill=(239, 68, 68, 255))
    draw.polygon([center, tr, br, bot], fill=(34, 197, 94, 255))

    lw = max(4, int(S * 0.068))
    white = (255, 255, 255, 255)
    for p in (tr, bot, tl):
        draw.line([center, p], fill=white, width=lw)

    jr = lw * 0.48
    for vx, vy in [center, tr, bot, tl]:
        draw.ellipse([vx - jr, vy - jr, vx + jr, vy + jr], fill=white)

    img.resize((256, 256), Image.Resampling.LANCZOS).save(ico_path, format="ICO", sizes=sizes)
    print("Ícone arestacad.ico gerado automaticamente.")
    return ico_path


def main() -> None:
    cwd = os.path.dirname(os.path.abspath(__file__))
    missing = [f for f in REQUIRED_FILES if not os.path.exists(os.path.join(cwd, f))]
    if missing:
        print("Erro: arquivos obrigatórios não encontrados na pasta:")
        for f in missing:
            print(f"  - {f}")
        sys.exit(1)

    sep = ";" if os.name == "nt" else ":"
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--onefile",
        "--windowed",
        "--name",
        "ArestaCAD",
        "--add-data",
        f"ArestaCAD-v1.0.0.html{sep}.",
        "--add-data",
        f"Engine.js{sep}.",
        "--add-data",
        f"Geradores.js{sep}.",
    ]

    ico_path = ensure_ico(cwd)
    if ico_path:
        cmd.extend(["--icon", "arestacad.ico", "--add-data", f"arestacad.ico{sep}."])

    ver_path = os.path.join(cwd, "version_info.txt")
    if os.name == "nt" and os.path.exists(ver_path):
        cmd.extend(["--version-file", "version_info.txt"])

    cmd.append("app.py")

    print("Gerando executável do ArestaCAD...")
    subprocess.run(cmd, cwd=cwd, check=True)
    ext = ".exe" if os.name == "nt" else ""
    print(f"\nConcluído! Executável gerado em: dist/ArestaCAD{ext}")


if __name__ == "__main__":
    main()