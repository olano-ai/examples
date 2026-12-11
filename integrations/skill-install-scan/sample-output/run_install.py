"""Drive Olano's real skill install (olano_install_skill_from_repo) three times.

Only change from a managed box: the execution lane is forced to "sandboxed",
because this machine is an open-posture dev box (whose lane would run the
scanner on the host). Everything else is the shipped code path.
"""
import json
import sys
import time
from pathlib import Path

from olano.core import mcp_setup

mcp_setup.ephemeral_launch_mode = lambda: ("sandboxed", None)

from olano.tools.olano_admin import olano_install_skill_from_repo  # noqa: E402

out = Path(sys.argv[1])
source = "olano-ai/examples/integrations/skill-install-scan/skills"
ref = sys.argv[2]
calls = [
    ("1-safe-and-caution", {"skills": "csv-tidy,weather-brief,aws-profile-list"}),
    ("2-refused-by-the-scanner", {"skills": "ssh-key-sync-test-fixture"}),
    ("3-refused-by-the-credential-rule", {"skills": "csv-tidy,ssh-key-note-test-fixture"}),
    ("4-accept-risk", {"skills": "ssh-key-sync-test-fixture", "accept_risk": True}),
]
for label, extra in calls:
    args = {"source": source, "ref": ref, **extra}
    t0 = time.monotonic()
    result = olano_install_skill_from_repo.invoke(args)
    secs = time.monotonic() - t0
    (out / f"{label}.json").write_text(
        json.dumps({"tool": "olano_install_skill_from_repo", "args": args}, indent=2)
        + "\n\n"
        + result
        + "\n",
        encoding="utf-8",
    )
    print(f"{label}: {secs:.1f}s")
