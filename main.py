"""The Fridge Texts at 3AM (make.fun): one line, at most 160 characters."""

LINE = "u up? the leftover noodles just told the cheese you're coming back for a third 'last bite' — bring a fork, lose the dignity, we all know how this ends."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
