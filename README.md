# iOS MP3 Installer

Share a YouTube video from your iPhone → get the MP3 on your phone → listen offline (on a plane, in the subway, anywhere).
Your computer (**Mac or Windows**) does the downloading; your iPhone is the remote control. Free, no App Store app, no account.

> **Let's be honest: nobody likes to read long stacked text anymore. So for the sake of that, I've written an AI prompt you can copy-paste to your chatbot, and it will break everything down for you.**
> Copy the block below, paste it into ChatGPT, Claude, Gemini or your own agent, and let it walk you through everything: what this does, how to set it up on *your* computer and iPhone, and what to do when something goes wrong. Ask it anything.

```text
You are my guide for the open-source project "iOS MP3 Installer" (github.com/younesaml/ios-mp3-installer).
Explain it to me simply, then help me set it up and use it step by step, one step at a time.
Wait for me to say "done" before the next step. Keep answers short. Assume I'm not technical.

PROJECT FACTS
- What: download YouTube videos as MP3 to an iPhone, to listen offline (music, podcasts).
- How: a small Python script (server.py) runs on my computer (Mac or Windows). An iPhone Shortcut
  called "Get MP3" appears in the YouTube app's Share menu. It sends the video link to the computer
  over home Wi-Fi. The computer downloads the audio (yt-dlp), converts it to MP3 (ffmpeg), sends it
  back, and deletes its own copy. The iPhone saves the MP3 (best place: On My iPhone > VLC).
- Works only when: the computer is on and awake, server.py is running, and the iPhone is on the
  SAME Wi-Fi. Download things BEFORE leaving home; playing them later needs no internet.
- Free. No App Store app needed except VLC (free). Android users don't need this.
- Personal use only: downloading from YouTube is against YouTube's terms.

SETUP ON A MAC (one time)
1. Download the project: GitHub page > Code > Download ZIP, unzip it (or git clone).
2. Python 3: macOS offers to install it automatically the first time you type python3 in Terminal
   (it installs Apple's "Command Line Tools"; click Install and wait).
3. Homebrew (free installer for Mac tools): from https://brew.sh. Asks for the Mac password.
   After installing, it prints "Next steps" with 2-3 commands: run them.
4. Tools: brew install yt-dlp ffmpeg deno
   (yt-dlp = downloader, ffmpeg = makes the MP3, deno = yt-dlp needs it to read YouTube).
5. Make the iPhone shortcut: in Terminal, in the project folder, run: python3 make_shortcut.py
   It creates "Get MP3.shortcut" with THIS Mac's Wi-Fi address built in, and signs it.
6. AirDrop "Get MP3.shortcut" to the iPhone (Finder > right-click > Share > AirDrop),
   then tap "Add Shortcut" on the iPhone.
7. Install VLC on the iPhone and open it once (this creates its folder in the Files app).

SETUP ON WINDOWS (one time)
1. Download the project: GitHub page > Code > Download ZIP, right-click > Extract All.
2. Tools: open PowerShell and run:
   winget install Python.Python.3.13 yt-dlp.yt-dlp Gyan.FFmpeg DenoLand.Deno
   Accept the prompts. Then close PowerShell.
3. Start it once: double-click "Windows - Start MP3 Installer.bat" in the project folder.
   If Windows says "Windows protected your PC": More info > Run anyway.
   If Windows Firewall asks: allow Python on PRIVATE networks.
   The window shows "Your computer's address", e.g. http://192.168.1.50:8790. Write it down.
4. On the iPhone, in Safari, open:
   https://github.com/younesaml/ios-mp3-installer/raw/main/iphone-shortcut/Get%20MP3.shortcut
   Download it, open it from Downloads, tap "Add Shortcut", and type the address from step 3.
5. Install VLC on the iPhone and open it once.

DAILY USE (both)
1. On the computer: double-click the start file for your system
   ("Mac - Start MP3 Installer.command" or "Windows - Start MP3 Installer.bat").
   Mac first time only: right-click > Open > Open (macOS warns about downloaded files).
   Keep that window open. Closing it (or Ctrl+C) stops it.
2. On the iPhone: YouTube > Share > More (...) > Get MP3. First time: tap Allow for everything.
3. When asked where to save: Browse > On My iPhone > VLC > Open.
4. Open VLC > Audio tab > play. Works offline.

TROUBLESHOOTING
- Nothing happens / no "Downloading" line in the computer's window: phone not reaching computer.
  Test: iPhone Safari > open the address the window shows (e.g. http://192.168.1.50:8790).
  Shows "iOS MP3 Installer is running." = connection OK. If not: same Wi-Fi? window open?
  Computer awake? Windows: the Wi-Fi must be set to "Private network" and Python allowed in the
  firewall. Mac: System Settings > Network > Firewall must allow Python.
- Worked before, stopped working: the computer's Wi-Fi address may have changed (router restart).
  Mac: run python3 make_shortcut.py again and AirDrop the new shortcut (delete the old one).
  Windows: open the Get MP3 shortcut on the iPhone and change the address in its first box.
- "Download failed": update the downloader. Mac: brew upgrade yt-dlp.
  Windows: winget upgrade yt-dlp.yt-dlp. (YouTube changes often.)
- Long podcasts take longer (a minute or two). Songs take a few seconds.
- Saved a text file instead of an MP3: open it, it contains the error message.

Start by asking me whether I have a Mac or a Windows PC.
```

---

## The full guide (for those who like reading)

### How it works

```
iPhone:    YouTube → Share → "Get MP3"
           │  sends the video link over your Wi-Fi
           ▼
Computer:  server.py → yt-dlp downloads the audio → ffmpeg makes the MP3
(Mac/PC)   │  sends the MP3 back, deletes its own copy
           ▼
iPhone:    you pick On My iPhone › VLC → play it anytime, no internet needed
```

**Remember:** your computer must be on, the start window must be open, and your iPhone must be on the same Wi-Fi.
Download your music and podcasts **before** you leave home.

**Pick your setup:** [Mac](#setup-on-a-mac-one-time) · [Windows](#setup-on-windows-one-time)

---

### Setup on a Mac (one time)

| What | Where |
|---|---|
| Python 3 | Comes with macOS: the first time you type `python3`, macOS offers to install it. Click **Install**. |
| Homebrew | [brew.sh](https://brew.sh) |
| yt-dlp, ffmpeg, deno | One Homebrew command (step 2) |
| VLC on the iPhone | App Store, free |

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

---

### Setup on Windows (one time)

| What | Where |
|---|---|
| Python, yt-dlp, ffmpeg, deno | One `winget` command (step 2). winget comes with Windows 10 and 11. |
| The Get MP3 shortcut | Downloaded straight onto the iPhone (step 4) |
| VLC on the iPhone | App Store, free |

**1. Get the project.** On the GitHub page click **Code → Download ZIP**, then right-click the ZIP → **Extract All**.

**2. Install the tools.** Open **PowerShell** (Start menu → type *PowerShell*) and run:

```powershell
winget install Python.Python.3.13 yt-dlp.yt-dlp Gyan.FFmpeg DenoLand.Deno
```

Accept the prompts. When it's done, close PowerShell.

**3. Start it once to get your address.** Double-click **Windows - Start MP3 Installer.bat** in the project folder.

> If Windows says *"Windows protected your PC"*: click **More info** → **Run anyway**.
> If Windows Firewall asks: allow Python on **Private networks**.

The window shows your computer's address. Write it down:

```
🎵 iOS MP3 Installer is running.
   Your computer's address: http://192.168.1.50:8790
```

**4. Add the shortcut to your iPhone.** On the iPhone, open this link in **Safari**:

**https://github.com/younesaml/ios-mp3-installer/raw/main/iphone-shortcut/Get%20MP3.shortcut**

Tap **Download**, open it from **Downloads**, tap **Add Shortcut**, and when it asks, type the address from step 3 exactly as shown.

**5. Install VLC** on your iPhone and open it once. This creates a **VLC** folder in the Files app, where your MP3s will go.

---

### Every time you want to download

**1. Start it on your computer:** double-click the start file for your system:

| Your computer | Double-click |
|---|---|
| Mac | **Mac - Start MP3 Installer.command** |
| Windows | **Windows - Start MP3 Installer.bat** |

> Mac, first time only: macOS may say it's from an unidentified developer. Right-click the file → **Open** → **Open**. After that, a normal double-click works. Tip: drag it to your Dock or Desktop.

A window opens. Keep it open while you download; close it to stop.

<details>
<summary>Prefer the command line?</summary>

Mac: `python3 ~/path/to/ios-mp3-installer/server.py`
Windows: `py C:\path\to\ios-mp3-installer\server.py`

</details>

**2. On your iPhone:** open a video in YouTube → **Share** → **More (⋯)** → **Get MP3**.
The first time, tap **Allow** for everything it asks.

**3. Save it:** when asked where, tap **Browse** → **On My iPhone** → **VLC** → **Open**.

**4. Listen:** open **VLC** → **Audio**. It plays offline, in the background and with the screen locked.

---

### Troubleshooting

| What you see | What to do |
|---|---|
| Nothing happens, no "⬇️ Downloading" line in the window | On the iPhone, open your computer's address in **Safari**. If it says *"iOS MP3 Installer is running."* the connection is fine. Otherwise check: same Wi-Fi? Window open? Computer awake? |
| Windows: Safari test doesn't load | Your Wi-Fi must be a **Private network** (Settings → Network & internet → Wi-Fi → your network → Private), and Python must be allowed in Windows Firewall. |
| It worked before, now nothing happens | Your computer's Wi-Fi address probably changed (router restart). **Mac:** run `python3 make_shortcut.py` again, delete the old shortcut on the iPhone, AirDrop the new one. **Windows:** open the Get MP3 shortcut on the iPhone and change the address in its first box. |
| "Already running in another window" | It's already started. Use that window. |
| A text file was saved instead of an MP3 | Open it: it contains the error. Usually fixed by updating the downloader: Mac `brew upgrade yt-dlp`, Windows `winget upgrade yt-dlp.yt-dlp`. |
| No **VLC** folder in Files | Open the VLC app once, then try again. |
| Long podcast takes a while | Normal: a 2-hour episode can take a minute or two. |

### Files

| File | What it does |
|---|---|
| `Mac - Start MP3 Installer.command` | Mac: double-click to start (no typing) |
| `Windows - Start MP3 Installer.bat` | Windows: double-click to start (no typing) |
| `server.py` | The computer side: receives the link, downloads, converts to MP3, sends it back |
| `make_shortcut.py` | Mac: builds and signs the "Get MP3" iPhone shortcut with your Mac's address |
| `iphone-shortcut/Get MP3.shortcut` | Universal shortcut (asks for the address when added). Used by Windows users |
| `Get MP3.shortcut` | Mac only, created by `make_shortcut.py`; not in Git because it contains your Mac's address |

### Good to know

- Everything runs on **your** computer and phone. Nothing is uploaded anywhere, and the computer deletes its copy after sending.
- The server only answers devices on your own network.
- For personal use. Downloading from YouTube is against YouTube's terms of service.
