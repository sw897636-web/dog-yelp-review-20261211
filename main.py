import os

line = "★★★☆☆ He tells the GPS \"good girl\" for one left turn, but six years of me not eating the couch gets \"what did you do?\" He shares his fries, so I'm renewing the lease."
out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(line + "\n")
