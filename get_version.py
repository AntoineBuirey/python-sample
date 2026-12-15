from version.version import Version
import os
import subprocess

def toCamelCase(s : str) -> str:
    parts = s.split("-")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])

tags = [Version.from_string(t) for t in os.listdir(".git/refs/tags")]
tags.sort(reverse=True)

branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"]).decode().strip()
last_commit = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode().strip()

version = tags[0] if tags else Version(0, 0, 0)
version.patch_increment()
version.prerelease = "dev"
version.metadata = f"{toCamelCase(branch)}.{last_commit[:7]}"
print(version)