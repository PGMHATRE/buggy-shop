"""Runs every buggy scenario, captures the REAL traceback, writes errors.json."""
import json, os, traceback
import app

ROOT = os.path.dirname(os.path.abspath(__file__))
events = []
for name, fn in app.SCENARIOS.items():
    try:
        fn()
    except Exception as e:
        tb = e.__traceback__
        frames = traceback.extract_tb(tb)
        # last frame that is inside this repo = where the bug is
        last = frames[-1]
        src = os.path.relpath(last.filename, os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
        events.append({
            "type": "error",
            "level": "error",
            "error_type": type(e).__name__,
            "message": str(e),
            "traceback": "".join(traceback.format_exception(type(e), e, tb)).replace(ROOT + os.sep, "").replace(ROOT + "/", ""),
            "source": src,
            "line": last.lineno,
            "context": {"scenario": name, "environment": "demo"},
        })

with open("errors.json", "w") as f:
    json.dump(events, f, indent=2)
print(f"Wrote {len(events)} error events to errors.json")
