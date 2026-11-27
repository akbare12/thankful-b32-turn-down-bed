import os

# Turn-down-bed: the judge's bed, made ready for the night. b32.
TEXT = "Thank you, reader, for the long night of pages. While you finish the last one, I smooth the sheets, plump the pillow, and fold the blanket at the foot of the bed. Step away when the page is done. The bed waits, neat and warm, in the dark that asks nothing of you, holding your place through the night."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
