# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'I rang three times at seven, but when he slapped my snooze button with his bare elbow and murmured a promise to finish the spreadsheet in his next life, I let him stay under the duvet.'
assert 1 <= len(ENTRY) <= 300

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# Revision alpha for makefun-alarm-excuse-note.
# End of entry.
# Revision alpha for makefun-alarm-excuse-note.
# Revision beta for makefun-alarm-excuse-note.
# Revision beta for makefun-alarm-excuse-note.
