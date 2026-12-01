"""Where an answer leaves the questions: the marker shown next to its Required action (web tables and PDFs).
Read from the authors' own wording, which is not changed; the markers and the guidance line are ours."""
import re

END = re.compile(r"end(ing)? this tool|return to the referring tool", re.I)
FINAL = re.compile(r"final decisions? outcome|proceed to (the )?final decision", re.I)
PAUSE = re.compile(r"\bpause\b|return to step \w+ (when|after|once)", re.I)

LABEL = {"end": "End of this tool", "final": "Go to the Final Decision", "pause": "Pause until resolved"}
GUIDE = ("Answer only the rows on your path: follow “Continue to Step …”. A row marked End of this tool ends it; "
         "Go to the Final Decision means stop asking and choose an outcome; Pause until resolved means stop until the "
         "missing information is available, then return to that step. You do not need to answer the other rows.")


def stop_kind(action: str):
    """'end', 'pause', 'final' or None for one Required action cell."""
    a = action or ""
    if END.search(a) and not re.search(r"continue to step", a, re.I):   # "…return to the referring Tool. Otherwise, continue…" is not an end
        return "end"
    if PAUSE.search(a):
        return "pause"
    if FINAL.search(a) and not re.search(r"continue to step", a, re.I):
        return "final"
    return None
