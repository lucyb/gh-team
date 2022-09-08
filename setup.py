import sys
from cx_Freeze import setup, Executable

options = {
    "build_exe": "gh-team",
}

# base="Win32GUI" should be used only for Windows GUI app
base = None
if sys.platform == "win32":
    base = "Win32GUI"

setup(
    name="gh-team",
    version="0.1",
    description="gh cli extension to manage teams",
    options={"build_exe": options},
    executables=[Executable("cli.py", target_name="gh-team", base=base)],
)
