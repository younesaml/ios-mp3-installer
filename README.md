# iOS MP3 Installer

Share a YouTube video from your iPhone, and the MP3 lands in your Files app,
ready to play offline (on a plane, wherever).

Your **Mac does the downloading**, and your **iPhone is the remote control**.

```
iPhone (Share → "Get MP3")  →  Mac (server.py downloads + converts)  →  MP3 saved on iPhone
```

## 1. Install the tools on the Mac (one time)

You need `yt-dlp` (the downloader), `ffmpeg` (makes the MP3) and `deno`
(yt-dlp needs it to read YouTube). Easiest way is Homebrew:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install yt-dlp ffmpeg deno
```

YouTube changes things often. If downloads stop working, run:

```bash
brew upgrade yt-dlp
```

## 2. Start the server on the Mac

```bash
cd ~/code-base/ios-mp3-installer
python3 server.py
```

It prints the address your iPhone uses, e.g. `http://Unes.local:8790`.
Keep the Terminal window open. Press **Ctrl+C** to stop.
The first time, macOS may ask to allow incoming connections. Click **Allow**.

## 3. Make the Shortcut on the iPhone (one time)

Open the **Shortcuts** app → **+** (new shortcut):

1. Tap the shortcut name at the top → rename it **Get MP3**.
2. Tap the **ⓘ** (details) → turn on **Show in Share Sheet**.
   Set it to receive **URLs** and **Text**.
3. Add action **Get Contents of URL**:
   - URL: `http://Unes.local:8790/mp3` (use the address the Mac printed)
   - Tap **Show More** → Method: **POST**
   - Request Body: **JSON** → add field: key `url`, type Text, value **Shortcut Input**
4. Add action **Save File**:
   - Turn off **Ask Where to Save** if you want, and pick a folder like
     `On My iPhone / Music`.
5. Done.

## 4. Use it

YouTube app → **Share** → **Get MP3**. Wait (songs: a few seconds;
long podcasts: a minute or two). The MP3 is saved in the Files app.

Play it offline from the Files app, or with the free VLC app for playlists
and background play.

**Remember:** your iPhone and Mac must be on the same Wi-Fi, and the server
must be running. Download your stuff *before* you leave home.
