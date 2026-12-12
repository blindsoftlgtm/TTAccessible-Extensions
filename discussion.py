from pathlib import Path
from ttx import Extension

tools = Extension("Discussion Assistant")
tools.open_panel("Open conversation history", "recaps")
tools.intelligence("List decisions", "Extract decisions and action items from the supplied text. Include owners only where stated.")
tools.intelligence("Plain language", "Rewrite the supplied text in plain language using short sentences. Keep technical names intact.")
tools.build(Path(__file__).with_name("Discussion.ttx"))
