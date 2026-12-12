# TTAccessible Extensions

Starter catalogue for TTAccessible 2.0 beta 2. Earlier builds cannot install extensions.

In the beta 2 app menu choose Install Extension → From a Source and enter https://github.com/blindsoftlgtm/TTAccessible-Extensions . Select a tool collection and review its actions before installing. Alternatively download a .ttx file and choose From a File, or paste its raw HTTPS address into From a Link.

- [Moderator Toolkit](Moderator.ttx) opens account, ban and server settings panels with the usual server permissions. It also opens Recaps and can draft announcements from text you provide.
- [Discussion Assistant](Discussion.ttx) opens Recaps and can extract decisions or rewrite pasted text in plain language.

Apple Intelligence tools require a compatible Mac with Apple Intelligence enabled on macOS 26 or later. Results stay in the tool window. No automatic posting or access to messages, audio or credentials.

## Write an extension

Use Python 3.8 or later. See [moderator.py](moderator.py) and [discussion.py](discussion.py). Run `python3 -B build.py` to rebuild these examples and the catalogue. Only run trusted Python source. Users install data files, which contain no executable Python.

The SDK in [ttx.py](ttx.py) supports up to 20 uniquely named actions per extension. Use `open_panel(title, panel)` with accounts, bans, properties or recaps, or `intelligence(title, prompt)` for a private on-device text tool. Call `build("Example.ttx")` to export. Names allow 64 UTF-8 bytes and prompts allow 1024, each on one line. A source provides an extensions.json array of packages on its default branch, up to 64 KiB in total and 20 packages.
