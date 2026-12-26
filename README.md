# iOS MP3 Installer

Share a YouTube video from your iPhone → get the MP3 on your phone → listen offline (on a plane, in the subway, anywhere).
Your Mac does the downloading; your iPhone is the remote control. Free, no App Store app, no account.

> **Let's be honest: nobody likes to read long stacked text anymore. So for the sake of that, I've written an AI prompt you can copy-paste to your chatbot, and it will break everything down for you.**
> Copy the block below, paste it into ChatGPT, Claude, Gemini or your own agent, and let it walk you through everything: what this does, how to set it up on *your* Mac and iPhone, and what to do when something goes wrong. Ask it anything.

```text
You are my guide for the open-source project "iOS MP3 Installer" (github.com/younesaml/ios-mp3-installer).
Explain it to me simply, then help me set it up and use it step by step, one step at a time.
Wait for me to say "done" before the next step. Keep answers short. Assume I'm not technical.

PROJECT FACTS
- What: download YouTube videos as MP3 to an iPhone, to listen offline (music, podcasts).
- How: a small Python script (server.py) runs on my Mac. An iPhone Shortcut called "Get MP3"
  appears in the YouTube app's Share menu. It sends the video link to the Mac over home Wi-Fi.
  The Mac downloads the audio (yt-dlp), converts it to MP3 (ffmpeg), sends it back, and deletes
  its own copy. The iPhone saves the MP3 (best place: On My iPhone > VLC).
- Works only when: the Mac is on and awake, server.py is running, and the iPhone is on the SAME
  Wi-Fi as the Mac. Download things BEFORE leaving home; playing them later needs no internet.
- Mac only for now (Windows not supported yet). Free. No App Store app needed except VLC (free).
- Personal use only: downloading from YouTube is against YouTube's terms.

REQUIREMENTS
- A Mac (Apple Silicon or Intel) and an iPhone, both on the same Wi-Fi.
- Python 3: macOS offers to install it automatically the first time you type python3 in Terminal
  (it installs Apple's "Command Line Tools"; click Install and wait).
- Homebrew (free installer for Mac tools): from https://brew.sh. Asks for the Mac password.
  After installing, it prints "Next steps" with 2-3 commands: run them.
- Tools via Homebrew: brew install yt-dlp ffmpeg deno
  (yt-dlp = downloader, ffmpeg = makes the MP3, deno = yt-dlp needs it to read YouTube).
- On iPhone: the Shortcuts app (built in) and VLC media player (free, App Store).

SETUP (one time)
1. Download the project: GitHub page > Code > Download ZIP, unzip it (or git clone).
2. Install Python, Homebrew and the tools (see REQUIREMENTS).
3. Make the iPhone shortcut: in Terminal, go to the project folder and run
   python3 make_shortcut.py
   It creates "Get MP3.shortcut" with THIS Mac's Wi-Fi address built in, and signs it.
4. AirDrop "Get MP3.shortcut" to the iPhone (Finder > right-click > Share > AirDrop),
   then tap "Add Shortcut" on the iPhone.
5. Install VLC on the iPhone and open it once (this creates its folder in the Files app).

DAILY USE
1. On the Mac: double-click "Start MP3 Installer.command" in the project folder
   (first time only: right-click > Open > Open, because macOS warns about downloaded files).
   Or in Terminal: python3 server.py (in the project folder). Keep that window open.
   It prints the address the iPhone uses. Ctrl+C or closing the window stops it.
2. On the iPhone: YouTube > Share > More (...) > Get MP3. First time: tap Allow for everything.
3. When asked where to save: Browse > On My iPhone > VLC > Open.
4. Open VLC > Audio tab > play. Works offline.

TROUBLESHOOTING
- Nothing happens / no "Downloading" line in the Mac's Terminal: phone not reaching Mac.
  Test: iPhone Safari > open the address server.py printed (e.g. http://192.168.1.50:8790).
  Shows "iOS MP3 Installer is running." = connection OK. If not: same Wi-Fi? server running?
  Mac awake? Mac firewall (System Settings > Network > Firewall) must allow Python.
- Worked before, stopped working: the Mac's Wi-Fi address may have changed (router restart).
  Run python3 make_shortcut.py again and AirDrop the new shortcut (delete the old one).
- "Address already in use": server.py is already running in another Terminal window. Fine.
- "Download failed": update the downloader: brew upgrade yt-dlp (YouTube changes often).
- Long podcasts take longer (a minute or two). Songs take a few seconds.
- Saved a text file instead of an MP3: open it, it contains the error message.

Start by asking me if I have a Mac and whether Python and Homebrew are installed.
```

---

## The full guide (for those who like reading)

### How it works

```
iPhone: YouTube → Share → "Get MP3"
        │  sends the video link over your Wi-Fi
        ▼
Mac:    server.py → yt-dlp downloads the audio → ffmpeg makes the MP3
        │  sends the MP3 back, deletes its own copy
        ▼
iPhone: you pick On My iPhone › VLC → play it anytime, no internet needed
```

**Remember:** your Mac must be on, `server.py` must be running, and your iPhone must be on the same Wi-Fi.
Download your music and podcasts **before** you leave home.

### What you need

| | What | Where |
|---|---|---|
| Mac | Python 3 | Comes with macOS: the first time you type `python3`, macOS offers to install it. Click **Install**. |
| Mac | Homebrew | [brew.sh](https://brew.sh) |
| Mac | yt-dlp, ffmpeg, deno | Installed with one Homebrew command (step 2) |
| iPhone | Shortcuts | Already on your iPhone |
| iPhone | VLC media player | App Store, free |

### Setup (one time)

**1. Get the project.** On the GitHub page click **Code → Download ZIP** and unzip it, or:

```bash
git clone https://github.com/younesaml/ios-mp3-installer.git
```

**2. Install the tools.** Go to [brew.sh](https://brew.sh), copy the command at the top, paste it into Terminal, and type your Mac password when asked. When it finishes it shows **"Next steps"** with a few commands: run them. Then:

```bash
brew install yt-dlp ffmpeg deno
```

Type `y` and press Return if it asks to proceed.

**3. Make your iPhone shortcut.** In Terminal:

```bash
cd ios-mp3-installer
```

```bash
python3 make_shortcut.py
```

This creates **Get MP3.shortcut** in the project folder, with your Mac's Wi-Fi address built in.

**4. Send it to your iPhone.** In Finder, right-click **Get MP3.shortcut** → **Share** → **AirDrop** → your iPhone. On the iPhone, tap **Add Shortcut**.

**5. Install VLC** on your iPhone and open it once. This creates a **VLC** folder in the Files app, where your MP3s will go.

### Every time you want to download

**1. Start the server on your Mac:** double-click **Start MP3 Installer.command** in the project folder.

> First time only: macOS may say it's from an unidentified developer. Right-click the file → **Open** → **Open**. After that, a normal double-click works. Tip: drag it to your Dock or Desktop.

Prefer Terminal? This does the same thing:

```bash
python3 ~/path/to/ios-mp3-installer/server.py
```

Replace `~/path/to` with where you put the project. Either way, a window opens and prints something like:

```
🎵 iOS MP3 Installer is running. Your iPhone can reach it at:
   http://192.168.1.50:8790
Keep this window open. Press Ctrl+C to stop.
```

**2. On your iPhone:** open a video in YouTube → **Share** → **More (⋯)** → **Get MP3**.
The first time, tap **Allow** for everything it asks.

**3. Save it:** when asked where, tap **Browse** → **On My iPhone** → **VLC** → **Open**.

**4. Listen:** open **VLC** → **Audio**. It plays offline, in the background and with the screen locked.

### Troubleshooting

| What you see | What to do |
|---|---|
| Nothing happens, no "⬇️ Downloading" line on the Mac | On the iPhone, open the address the server printed in **Safari**. If it says *"iOS MP3 Installer is running."* the connection is fine; otherwise check: same Wi-Fi? server running? Mac awake? |
| It worked before, now nothing happens | Your Mac's Wi-Fi address probably changed (router restart). Run `python3 make_shortcut.py` again, delete the old shortcut on the iPhone, AirDrop the new one. |
| `Address already in use` | The server is already running in another Terminal window. Nothing to fix. |
| A text file was saved instead of an MP3 | Open it: it contains the error. Usually fixed by `brew upgrade yt-dlp` (YouTube changes often). |
| No **VLC** folder in Files | Open the VLC app once, then try again. |
| Long podcast takes a while | Normal: a 2-hour episode can take a minute or two. |

### Files

| File | What it does |
|---|---|
| `Start MP3 Installer.command` | Double-click to start the server (no typing) |
| `server.py` | The Mac side: receives the link, downloads, converts to MP3, sends it back |
| `make_shortcut.py` | Builds and signs the "Get MP3" iPhone shortcut for your Mac's address |
| `Get MP3.shortcut` | Created by `make_shortcut.py`; not in Git because it contains your Mac's address |

### Good to know

- Everything runs on **your** Mac and phone. Nothing is uploaded anywhere, and the Mac deletes its copy after sending.
- The server only answers devices on your own network.
- For personal use. Downloading from YouTube is against YouTube's terms of service.
