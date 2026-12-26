#!/usr/bin/env python3
"""Builds the "Get MP3" iPhone shortcut and signs it so iOS will accept it.

Run:  python3 make_shortcut.py
      (or python3 make_shortcut.py 192.168.1.50 to choose the address yourself)
Makes: "Get MP3.shortcut" in this folder, pointing at THIS Mac's Wi-Fi address.
AirDrop it to your iPhone and tap "Add Shortcut".
"""
import plistlib
import socket
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = 8790


def wifi_ip():
    """This Mac's address on the local network (no data is actually sent)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            return s.getsockname()[0]
    except OSError:
        return None


MAC_IP = sys.argv[1] if len(sys.argv) > 1 else wifi_ip()
if not MAC_IP:
    sys.exit("Couldn't find this Mac's Wi-Fi address. Connect to Wi-Fi, or run:\n"
             "  python3 make_shortcut.py <your Mac's IP address>")
MAC_ADDRESS = f"http://{MAC_IP}:{PORT}/mp3"
OBJ = "￼"  # placeholder character Shortcuts uses for a variable inside text


def text(value):
    return {"Value": {"string": value, "attachmentsByRange": {}},
            "WFSerializationType": "WFTextTokenString"}


def shortcut_input_text():
    return {"Value": {"string": OBJ, "attachmentsByRange": {"{0, 1}": {"Type": "ExtensionInput"}}},
            "WFSerializationType": "WFTextTokenString"}


download_id = str(uuid.uuid4()).upper()

actions = [
    {   # Get Contents of URL  (POST {"url": <Shortcut Input>} to the Mac)
        "WFWorkflowActionIdentifier": "is.workflow.actions.downloadurl",
        "WFWorkflowActionParameters": {
            "UUID": download_id,
            "WFURL": MAC_ADDRESS,
            "WFHTTPMethod": "POST",
            "WFHTTPBodyType": "JSON",
            "ShowHeaders": False,
            "WFJSONValues": {
                "Value": {"WFDictionaryFieldValueItems": [
                    {"WFItemType": 0, "WFKey": text("url"), "WFValue": shortcut_input_text()},
                ]},
                "WFSerializationType": "WFDictionaryFieldValue",
            },
        },
    },
    {   # Save File  (asks where to save: pick On My iPhone > VLC)
        "WFWorkflowActionIdentifier": "is.workflow.actions.documentpicker.save",
        "WFWorkflowActionParameters": {
            "WFAskWhereToSave": True,
            "WFInput": {
                "Value": {"Type": "ActionOutput", "OutputUUID": download_id,
                          "OutputName": "Contents of URL"},
                "WFSerializationType": "WFTextTokenAttachment",
            },
        },
    },
]

workflow = {
    "WFWorkflowActions": actions,
    "WFWorkflowClientVersion": "2700",
    "WFWorkflowMinimumClientVersion": 900,
    "WFWorkflowMinimumClientVersionString": "900",
    "WFWorkflowIcon": {"WFWorkflowIconStartColor": 4282601983, "WFWorkflowIconGlyphNumber": 61440},
    "WFWorkflowImportQuestions": [],
    "WFWorkflowTypes": ["ActionExtension"],                       # show in Share Sheet
    "WFWorkflowInputContentItemClasses": ["WFURLContentItem", "WFStringContentItem"],
    "WFWorkflowOutputContentItemClasses": [],
    "WFWorkflowHasShortcutInputVariables": True,
}


def main():
    out = HERE / "Get MP3.shortcut"
    with tempfile.TemporaryDirectory() as tmp:
        unsigned = Path(tmp) / "unsigned.shortcut"
        with open(unsigned, "wb") as f:
            plistlib.dump(workflow, f, fmt=plistlib.FMT_BINARY)
        result = subprocess.run(
            ["shortcuts", "sign", "--mode", "anyone", "--input", str(unsigned), "--output", str(out)],
            capture_output=True, text=True,
        )
    if result.returncode != 0 or not out.exists():
        sys.exit(f"Signing failed:\n{result.stderr or result.stdout}")
    print(f"Made: {out}")
    print(f"It sends links to: {MAC_ADDRESS}")
    print("Next: AirDrop it to your iPhone and tap 'Add Shortcut'.")


if __name__ == "__main__":
    main()
