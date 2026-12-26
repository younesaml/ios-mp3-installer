#!/usr/bin/env python3
"""iOS MP3 Installer: a small server that your iPhone Shortcut talks to.

Start it with:   python3 server.py
Stop it with:    Ctrl+C (or close the Terminal window)

Your iPhone sends a YouTube link, this Mac downloads the audio,
turns it into an MP3, sends it back, and deletes its temporary copy.
"""
import ipaddress
import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse

PORT = 8790
HERE = Path(__file__).resolve().parent
DOWNLOAD_TIMEOUT = 30 * 60  # seconds; long podcasts can take a while

YOUTUBE_HOSTS = {
    "youtube.com", "www.youtube.com", "m.youtube.com",
    "music.youtube.com", "youtu.be",
}
URL_RE = re.compile(r"https?://\S+")

# Make sure Homebrew tools (yt-dlp needs deno) are found even if Terminal's PATH lacks them.
os.environ["PATH"] = os.pathsep.join(
    [str(HERE / "bin"), "/opt/homebrew/bin", "/usr/local/bin", os.environ.get("PATH", "")]
)


def find_tool(name):
    """Prefer a copy in ./bin, otherwise whatever is installed on the Mac."""
    local = HERE / "bin" / name
    if local.exists():
        return str(local)
    for path in (shutil.which(name), f"/opt/homebrew/bin/{name}", f"/usr/local/bin/{name}"):
        if path and Path(path).exists():
            return path
    return None


def extract_youtube_url(text):
    """The share sheet sometimes sends extra text; pull out the YouTube link."""
    for match in URL_RE.findall(text or ""):
        host = (urlparse(match).hostname or "").lower()
        if host in YOUTUBE_HOSTS:
            return match
    return None


def is_nearby(ip):
    """Only answer devices on your own network (home Wi-Fi, or Tailscale later)."""
    try:
        return not ipaddress.ip_address(ip).is_global
    except ValueError:
        return False


def download_mp3(url, workdir):
    ytdlp, ffmpeg = find_tool("yt-dlp"), find_tool("ffmpeg")
    if not ytdlp or not ffmpeg:
        raise RuntimeError("yt-dlp or ffmpeg is not installed on the Mac.")
    cmd = [
        ytdlp, url,
        "--no-playlist",
        "-x", "--audio-format", "mp3", "--audio-quality", "0",
        "--embed-metadata", "--embed-thumbnail", "--convert-thumbnails", "jpg",
        "--ffmpeg-location", ffmpeg,
        "-o", str(Path(workdir) / "%(title).150B.%(ext)s"),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=DOWNLOAD_TIMEOUT)
    mp3s = list(Path(workdir).glob("*.mp3"))
    if result.returncode != 0 or not mp3s:
        last_lines = "\n".join((result.stderr or result.stdout).strip().splitlines()[-5:])
        raise RuntimeError(f"Download failed:\n{last_lines}")
    return mp3s[0]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/mp3":
            self.handle_request(parse_qs(parsed.query).get("url", [""])[0])
        else:
            self.reply_text(200, "iOS MP3 Installer is running.")

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length).decode("utf-8", "replace")
        try:
            data = json.loads(body)
            text = data.get("url", "") if isinstance(data, dict) else str(data)
        except ValueError:
            text = parse_qs(body).get("url", [body])[0]
        self.handle_request(text)

    def handle_request(self, text):
        if not is_nearby(self.client_address[0]):
            return self.reply_text(403, "Not allowed from outside your network.")
        url = extract_youtube_url(text)
        if not url:
            return self.reply_text(400, "That doesn't look like a YouTube link.")

        print(f"\n⬇️  Downloading: {url}")
        with tempfile.TemporaryDirectory(prefix="ios-mp3-") as workdir:
            try:
                mp3 = download_mp3(url, workdir)
            except subprocess.TimeoutExpired:
                return self.reply_text(504, "Took too long, gave up.")
            except RuntimeError as err:
                print(f"❌ {err}")
                return self.reply_text(500, str(err))
            self.send_file(mp3)
            print(f"✅ Sent: {mp3.name}")
        # The temporary folder (and the MP3 copy on the Mac) is deleted here.

    def send_file(self, path):
        ascii_name = path.name.encode("ascii", "replace").decode().replace("?", "_").replace('"', "")
        self.send_response(200)
        self.send_header("Content-Type", "audio/mpeg")
        self.send_header("Content-Length", str(path.stat().st_size))
        self.send_header(
            "Content-Disposition",
            f"attachment; filename=\"{ascii_name}\"; filename*=UTF-8''{quote(path.name)}",
        )
        self.end_headers()
        with open(path, "rb") as f:
            shutil.copyfileobj(f, self.wfile)

    def reply_text(self, code, message):
        data = message.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass  # keep the Terminal quiet; we print our own messages


def mac_addresses():
    names = []
    try:
        local_name = subprocess.run(
            ["scutil", "--get", "LocalHostName"], capture_output=True, text=True
        ).stdout.strip()
        if local_name:
            names.append(f"http://{local_name}.local:{PORT}")
    except OSError:
        pass
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))  # no data is sent; just finds the Wi-Fi IP
            names.append(f"http://{s.getsockname()[0]}:{PORT}")
    except OSError:
        pass
    return names


def main():
    missing = [t for t in ("yt-dlp", "ffmpeg") if not find_tool(t)]
    if missing:
        print(f"⚠️  Missing tools: {', '.join(missing)}. See README.md to install them.")
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print("🎵 iOS MP3 Installer is running. Your iPhone can reach it at:")
    for addr in mac_addresses():
        print(f"   {addr}")
    print("Keep this window open. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
