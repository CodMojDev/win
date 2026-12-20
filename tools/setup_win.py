import base64
import hashlib
import zipfile
import sysconfig
import pathlib

NAME = "win"
VERSION = "1.0.0"
INCLUDE = ["."]
PLATFORM = sysconfig.get_platform().replace("-", "_")
TAG = f"py3-none-{PLATFORM}"
SUMMARY = "Windows C++ & COM bridge complex type library for Python."
REQUIRES_PYTHON = ">=3.8, <3.16"

def _sha256_b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()

def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    whl_name = f"{NAME}-{VERSION}-py3-none-{PLATFORM}.whl"
    whl_path = pathlib.Path(wheel_directory) / whl_name
    dist_info = f"{NAME}-{VERSION}.dist-info"
    records = []

    with zipfile.ZipFile(whl_path, "w", zipfile.ZIP_DEFLATED) as zf:
        def add_bytes(arcname: str, data: bytes) -> None:
            zf.writestr(arcname, data)
            records.append(f"{arcname},sha256={_sha256_b64(data)},{len(data)}")

        for item in INCLUDE:
            src = pathlib.Path(item)
            files = [src] if src.is_file() else sorted(p for p in src.rglob("*") if p.is_file())
            for file in files:
                s = str(file)
                if '.git' in s:
                    continue
                if '__pycache__' in s:
                    continue
                if 'win.code-workspace' in s:
                    continue
                if 'guids.dat' in s:
                    continue
                if 'pyproject.toml' in s:
                    continue
                add_bytes(f'{NAME}/{file.as_posix()}', file.read_bytes())

        metadata = (f"Metadata-Version: 2.1\n"
                    f"Name: {NAME}\n"
                    f"Version: {VERSION}\n"
                    f"Summary: {SUMMARY}\n"
                    f"Requires-Python: {REQUIRES_PYTHON}\n")
        add_bytes(f"{dist_info}/METADATA", metadata.encode())
        add_bytes(f"{dist_info}/WHEEL", f"Wheel-Version: 1.0\nGenerator: raw\nRoot-Is-Purelib: false\nTag: {TAG}\n".encode())
        
        entry_points = "[console_scripts]\nwin-glgen = win.tools.glgen:main\n"
        add_bytes(f"{dist_info}/entry_points.txt", entry_points.encode())

        records.append(f"{dist_info}/RECORD,,")
        zf.writestr(f"{dist_info}/RECORD", "\n".join(records) + "\n")

    return whl_name