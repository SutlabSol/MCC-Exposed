from concurrent.futures import ThreadPoolExecutor
import ctypes
from pathlib import Path
import shutil
import subprocess
import sys

steam = Path(r"C:\Program Files (x86)\Steam\steamapps\common")
work = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
ctypes.windll.kernel32.SetErrorMode(0x0001 | 0x0002 | 0x8000)


def probe(kit):
    source = steam / kit
    for program in ("tool.exe", "tool_fast.exe"):
        if not (source / program).is_file():
            continue
        sandbox = work / kit / program.removesuffix(".exe")
        sandbox.mkdir(parents=True, exist_ok=True)
        for path in [*source.glob("*.dll"), source / "steam_appid.txt", source / "build_tag.txt", source / program]:
            if path.is_file():
                shutil.copyfile(path, sandbox / path.name)
        for library in (source / "bin").glob("*.dll"):
            if not library.name.lower().startswith("managed"):
                (sandbox / "bin").mkdir(exist_ok=True)
                shutil.copyfile(library, sandbox / "bin" / library.name)
        arguments = sys.argv[3:]
        suffix = "-help.txt" if arguments else "-usage.txt"
        transcript = output / kit / "Information" / (program.removesuffix(".exe") + suffix)
        with transcript.open("wb") as file:
            file.write(f"{' '.join([program, *arguments])} in isolated directory\r\n".encode())
            file.flush()
            try:
                result = subprocess.run([str(sandbox / program), *arguments], cwd=sandbox, stdout=file,
                    stderr=subprocess.STDOUT, timeout=25, check=False)
                file.write(f"\r\nExit status {result.returncode:#x}\r\n".encode())
            except subprocess.TimeoutExpired:
                file.write(b"\r\nExited after 25-second timeout.\r\n")
        contents = transcript.read_bytes().replace(str(sandbox).encode() + b"\\", b"")
        transcript.write_bytes(contents)
        print(kit, program, transcript.stat().st_size, flush=True)


with ThreadPoolExecutor(max_workers=3) as executor:
    list(executor.map(probe, ("HCEEK", "H2EK", "H3EK", "H3ODSTEK", "HREK", "H4EK", "H2AMPEK")))
