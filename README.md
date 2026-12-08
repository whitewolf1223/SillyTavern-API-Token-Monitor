# API Token Monitor for SillyTavern

Displays actual Google AI Studio API usage: input, output, thinking, cached tokens, total, proxy token count and finish reason. No extra AI requests. Stores up to 200 records locally in the browser.

## Installation

This version requires a server patch, not just installation through the Extensions menu. Supports non-streaming Google AI Studio responses where the server receives usageMetadata.

On the SillyTavern host:

```bash
git clone https://github.com/whitewolf1223/SillyTavern-API-Token-Monitor.git
cd SillyTavern-API-Token-Monitor
python3 install.py /path/to/SillyTavern
```

For another SillyTavern user, add `--user HANDLE`. Restart SillyTavern and refresh the browser. Enable the extension if necessary. Disable streaming for the supported mode.

The installer backs up the modified server file and checks JavaScript syntax. It stops if the expected server source pattern is not found. Server updates may overwrite the patch. Compatibility with your exact installation has not been runtime-tested.

## Removal

```bash
python3 install.py /path/to/SillyTavern --undo
```

Restart SillyTavern afterward. Undo restores the original backup, so inspect it before using undo after a SillyTavern update.

API token counts are not proxy quota units. Missing fields are displayed as a dash; streaming usage is not guaranteed. The extension records only requests observed by the current browser.
