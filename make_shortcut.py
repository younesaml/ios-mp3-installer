#!/usr/bin/env python3
"""Builds the "Get MP3" iPhone shortcut and signs it so iOS will accept it. Mac only.

Mac users:
  python3 make_shortcut.py
      Makes "Get MP3.shortcut" in this folder with THIS Mac's Wi-Fi address built in.
      AirDrop it to your iPhone and tap "Add Shortcut".
  python3 make_shortcut.py 192.168.1.50
      Same, but with the address you choose.

Project maintainer (for Windows users):
  python3 make_shortcut.py --any
      Makes "iphone-shortcut/Get MP3.shortcut", a universal version that asks for the
      computer's address when someone adds it. This one is committed to GitHub so
      Windows users can download it straight onto their iPhone.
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
OBJ = "￼"  # placeholder character Shortcuts uses for a variable inside text
EXAMPLE_ADDRESS = f"http://192.168.1.50:{PORT}"


def wifi_ip():
    """This Mac's address on the local network (no data is actually sent)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("10.255.255.255", 1))
            return s.getsockname()[0]
    except OSError:
        return None


def text(value):
    return {"Value": {"string": value, "attachmentsByRange": {}},
            "WFSerializationType": "WFTextTokenString"}


def text_with_variable(before, variable, after=""):
    """Text containing one variable, e.g. "<Shortcut Input>" or "<Text>/mp3"."""
    return {"Value": {"string": before + OBJ + after,
                      "attachmentsByRange": {f"{{{len(before)}, 1}}": variable}},
            "WFSerializationType": "WFTextTokenString"}


SHORTCUT_INPUT = {"Type": "ExtensionInput"}


def build_actions(universal, address):
    download_id = str(uuid.uuid4()).upper()
    actions = []

    if universal:
        # Action 0: a Text box holding the computer's address. When someone adds the
        # shortcut, iOS asks them to fill it in (see the import question below).
        text_id = str(uuid.uuid4()).upper()
        actions.append({
            "WFWorkflowActionIdentifier": "is.workflow.actions.gettext",
            "WFWorkflowActionParameters": {"UUID": text_id, "WFTextActionText": text(EXAMPLE_ADDRESS)},
        })
        address_var = {"Type": "ActionOutput", "OutputUUID": text_id, "OutputName": "Text"}
        url = text_with_variable("", address_var, "/mp3")
    else:
        url = f"{address}/mp3"

    actions.append({   # Get Contents of URL: POST {"url": <Shortcut Input>} to the computer
        "WFWorkflowActionIdentifier": "is.workflow.actions.downloadurl",
        "WFWorkflowActionParameters": {
            "UUID": download_id,
            "WFURL": url,
            "WFHTTPMethod": "POST",
            "WFHTTPBodyType": "JSON",
            "ShowHeaders": False,
            "WFJSONValues": {
                "Value": {"WFDictionaryFieldValueItems": [
                    {"WFItemType": 0, "WFKey": text("url"),
                     "WFValue": text_with_variable("", SHORTCUT_INPUT)},
                ]},
                "WFSerializationType": "WFDictionaryFieldValue",
            },
        },
    })
    actions.append({   # Save File: asks where to save (pick On My iPhone > VLC)
        "WFWorkflowActionIdentifier": "is.workflow.actions.documentpicker.save",
        "WFWorkflowActionParameters": {
            "WFAskWhereToSave": True,
            "WFInput": {
                "Value": {"Type": "ActionOutput", "OutputUUID": download_id,
                          "OutputName": "Contents of URL"},
                "WFSerializationType": "WFTextTokenAttachment",
            },
        },
    })
    return actions


def build_workflow(universal, address):
    questions = []
    if universal:
        questions.append({
            "ActionIndex": 0,
            "Category": "Parameter",
            "ParameterKey": "WFTextActionText",
            "DefaultValue": EXAMPLE_ADDRESS,
            "Text": "Type your computer's address, exactly as the iOS MP3 Installer "
                    "window shows it (for example http://192.168.1.50:8790).",
        })
    return {
        "WFWorkflowActions": build_actions(universal, address),
        "WFWorkflowClientVersion": "2700",
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowIcon": {"WFWorkflowIconStartColor": 4282601983, "WFWorkflowIconGlyphNumber": 61440},
        "WFWorkflowImportQuestions": questions,
        "WFWorkflowTypes": ["ActionExtension"],                       # show in Share Sheet
        "WFWorkflowInputContentItemClasses": ["WFURLContentItem", "WFStringContentItem"],
        "WFWorkflowOutputContentItemClasses": [],
        "WFWorkflowHasShortcutInputVariables": True,
    }


def sign(workflow, out):
    out.parent.mkdir(exist_ok=True)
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


def main():
    args = sys.argv[1:]
    if args and args[0] == "--any":
        out = HERE / "iphone-shortcut" / "Get MP3.shortcut"
        sign(build_workflow(universal=True, address=None), out)
        print(f"Made the universal shortcut: {out}")
        print("It asks for the computer's address when someone adds it.")
        return

    ip = args[0] if args else wifi_ip()
    if not ip:
        sys.exit("Couldn't find this Mac's Wi-Fi address. Connect to Wi-Fi, or run:\n"
                 "  python3 make_shortcut.py <your Mac's IP address>")
    address = f"http://{ip}:{PORT}"
    out = HERE / "Get MP3.shortcut"
    sign(build_workflow(universal=False, address=address), out)
    print(f"Made: {out}")
    print(f"It sends links to: {address}/mp3")
    print("Next: AirDrop it to your iPhone and tap 'Add Shortcut'.")


if __name__ == "__main__":
    main()
