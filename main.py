from pathlib import Path

# THE EDITOR: a newspaper obituary desk where the ink decides who lives.
# Trim a line from someone's obituary and they are spared; let it go to
# print and the death notice becomes a death sentence that same night.
# Every shift is a moral puzzle: which strangers do you save, and which
# do you condemn with a single keystroke before the presses roll?
PITCH = "THE EDITOR: Edit the obituaries of people still alive; cut one line and they live forever, print it and they die tonight."

assert 1 <= len(PITCH) <= 140 and PITCH.strip() and "\n" not in PITCH and "\r" not in PITCH

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")
