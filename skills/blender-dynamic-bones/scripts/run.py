"""Run the local Dynamic Bones profile without changing normal Blender preferences."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PROFILE = Path(os.environ["DYNAMIC_BONES_PROFILE"]) if os.environ.get("DYNAMIC_BONES_PROFILE") else None
DEFAULT_EXE = Path(os.environ.get("BLENDER_EXE", ""))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--blend", type=Path, help="Existing input .blend, without auto-execution")
    modes = ap.add_mutually_exclusive_group()
    modes.add_argument("--ui", action="store_true", help="Open an interactive Blender window")
    modes.add_argument("--script", type=Path, help="Run a trusted .py file after inspection")
    modes.add_argument("--check", action="store_true", help="Inspect installation and scene (default)")
    ap.add_argument("args", nargs=argparse.REMAINDER)
    opt = ap.parse_args()
    if opt.args and (not opt.script or opt.args[0] != "--"):
        ap.error("Pass script arguments after --, with --script.")
    executable = DEFAULT_EXE if DEFAULT_EXE.is_file() else Path(os.environ.get("BLENDER_EXE",""))
    if PROFILE is None or not PROFILE.is_absolute() or not executable.is_file():
        ap.error("Set DYNAMIC_BONES_PROFILE and BLENDER_EXE to the configured profile and Blender executable")
    for file in (executable, PROFILE/"config/userpref.blend", PROFILE/"scripts/addons/dynamic_bones/__init__.py", HERE/"inspect_db.py"):
        if not file.is_file():
            ap.error(f"Missing local component: {file}")
    env = os.environ.copy()
    for key, folder in {"RESOURCES":"","CONFIG":"config","SCRIPTS":"scripts","EXTENSIONS":"extensions"}.items():
        env["BLENDER_USER_"+key] = str(PROFILE/folder)
    cmd = [str(executable), "--disable-autoexec", "--offline-mode"]
    if not opt.ui:
        cmd.extend(["--background", "--python-exit-code","11"])
    if opt.blend:
        if opt.blend.suffix.lower()!=".blend" or not opt.blend.is_file():
            ap.error("Expected an existing .blend file")
        cmd.append(str(opt.blend.resolve()))
    if opt.ui:
        subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
        return 0
    cmd.extend(["-P",str(HERE/"inspect_db.py")])
    if opt.script:
        if opt.script.suffix.lower()!=".py" or not opt.script.is_file():
            ap.error("Expected an existing .py file")
        cmd.extend(["-P",str(opt.script.resolve()),*opt.args])
    return subprocess.run(cmd,env=env).returncode

if __name__=="__main__":
    sys.exit(main())
