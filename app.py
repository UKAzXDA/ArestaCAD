# ArestaCAD — Modelagem 3D Offline
# Desenvolvido por @UKAzXDA (ukazxda@gmail.com)

import functools
import http.server
import os
import socketserver
import sys
import threading
import webview


def get_resource_dir() -> str:
    if hasattr(sys, "_MEIPASS"):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def start_local_server(directory: str) -> tuple[ThreadedHTTPServer, int]:
    handler = functools.partial(QuietHandler, directory=directory)
    # Porta fixa garante que o localStorage (projetos salvos) persista entre sessões
    for port in list(range(48731, 48741)) + [0]:
        try:
            server = ThreadedHTTPServer(("127.0.0.1", port), handler)
            actual_port = server.server_address[1]
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            return server, actual_port
        except OSError:
            continue
    raise RuntimeError("Não foi possível iniciar o servidor local do ArestaCAD.")


def main() -> None:
    base_dir = get_resource_dir()
    entry_file = "ArestaCAD-v1.0.0.html"
    entry_path = os.path.join(base_dir, entry_file)

    if not os.path.exists(entry_path):
        raise FileNotFoundError(
            f"Arquivo não encontrado: {entry_path}. "
            "Mantenha ArestaCAD-v1.0.0.html, Engine.js e Geradores.js na mesma pasta."
        )

    # Garante que exportações (.STL, .OBJ, .JSON) funcionem sem bloqueio no WebView2
    webview.settings["ALLOW_DOWNLOADS"] = True

    server, port = start_local_server(base_dir)
    storage_dir = os.path.join(os.path.expanduser("~"), ".arestacad_data")
    os.makedirs(storage_dir, exist_ok=True)

    url = f"http://127.0.0.1:{port}/{entry_file}"
    webview.create_window(
        title="ArestaCAD — Modelagem 3D",
        url=url,
        width=1360,
        height=840,
        min_size=(960, 640),
        background_color="#f6f7f9",
    )

    icon_path = os.path.join(base_dir, "arestacad.ico")
    start_kwargs = {"private_mode": False, "storage_path": storage_dir}
    if os.path.exists(icon_path) and os.name != "nt":
        start_kwargs["icon"] = icon_path

    try:
        webview.start(**start_kwargs)
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()