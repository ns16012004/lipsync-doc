"""
utils/helpers.py
Shared utilities used across all lip-sync notebooks.
"""

import os
import sys
import time
import subprocess
import urllib.request
from pathlib import Path
from IPython.display import Video, display, HTML


# ── Environment detection ──────────────────────────────────────────────────────

def is_colab() -> bool:
    try:
        import google.colab
        return True
    except ImportError:
        return False


def is_sagemaker() -> bool:
    return "AWS_DEFAULT_REGION" in os.environ or os.path.exists("/home/ec2-user")


def check_gpu():
    """Print GPU info and warn if no GPU is available."""
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            gpu_info = result.stdout.strip()
            print(f"✅  GPU detected: {gpu_info}")
            return True
        else:
            print("⚠️  No GPU detected. Lip-sync models will be very slow on CPU.")
            return False
    except FileNotFoundError:
        print("⚠️  nvidia-smi not found. Running on CPU.")
        return False


def print_env():
    """Print environment summary."""
    env = "Google Colab" if is_colab() else ("AWS SageMaker" if is_sagemaker() else "Local")
    print(f"{'='*55}")
    print(f"  Environment : {env}")
    print(f"  Python      : {sys.version.split()[0]}")
    check_gpu()
    print(f"{'='*55}\n")


# ── File helpers ───────────────────────────────────────────────────────────────

def ensure_dir(path: str) -> str:
    Path(path).mkdir(parents=True, exist_ok=True)
    return path


def download_file(url: str, dest: str, label: str = "") -> str:
    """Download a file with progress indicator."""
    if os.path.exists(dest):
        print(f"  ↩  Already exists: {dest}")
        return dest
    label = label or os.path.basename(dest)
    print(f"  ⬇  Downloading {label} ...", end=" ", flush=True)
    urllib.request.urlretrieve(url, dest)
    size_mb = os.path.getsize(dest) / 1_048_576
    print(f"done ({size_mb:.1f} MB)")
    return dest


def run(cmd: str, cwd: str = None, check: bool = True):
    """Run a shell command, stream output, raise on error."""
    print(f"\n$ {cmd}\n{'─'*50}")
    result = subprocess.run(
        cmd, shell=True, cwd=cwd,
        stdout=sys.stdout, stderr=sys.stderr
    )
    if check and result.returncode != 0:
        raise RuntimeError(f"Command failed (exit {result.returncode}): {cmd}")
    return result


def pip_install(*packages: str):
    """Install packages quietly."""
    pkgs = " ".join(packages)
    print(f"  📦  Installing: {pkgs}")
    subprocess.run(
        f"pip install -q {pkgs}",
        shell=True, check=True,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    print(f"  ✅  Done")


def clone_repo(url: str, dest: str, branch: str = None):
    """Clone a repo if it does not already exist."""
    if os.path.exists(dest):
        print(f"  ↩  Repo already cloned: {dest}")
        return
    branch_flag = f"--branch {branch}" if branch else ""
    run(f"git clone --depth 1 {branch_flag} {url} {dest}")


# ── Upload helpers ─────────────────────────────────────────────────────────────

def upload_photo_colab() -> str:
    """Colab file uploader — returns path to uploaded photo."""
    from google.colab import files
    print("📂  Please upload your doctor photo (JPG or PNG):")
    uploaded = files.upload()
    fname = list(uploaded.keys())[0]
    print(f"✅  Uploaded: {fname}")
    return fname


def get_photo(default_path: str = "assets/sample_doctor.jpg") -> str:
    """
    Get doctor photo:
    - Colab: triggers upload widget
    - SageMaker / local: uses default_path (place photo there first)
    """
    if is_colab():
        return upload_photo_colab()
    if os.path.exists(default_path):
        print(f"✅  Using photo: {default_path}")
        return default_path
    raise FileNotFoundError(
        f"Photo not found at '{default_path}'.\n"
        "Place your doctor photo at that path and re-run."
    )


# ── TTS helpers ────────────────────────────────────────────────────────────────

SAMPLE_SCRIPT = """Hello Mr. Sharma,

I am Dr. Mehta. I reviewed your blood pressure readings from Monday \
and they look much better than last week. Your medication is working well.

Please continue taking one tablet every morning after breakfast. \
Do not skip even if you feel fine.

Come in for your follow-up on the 15th. If you feel any dizziness \
or chest tightness before that, please call the clinic immediately.

Take care and rest well. Goodbye."""


def get_script(custom: str = None) -> str:
    """Return patient script — custom or sample."""
    if custom:
        return custom.strip()
    print("ℹ️   Using built-in sample patient script.")
    return SAMPLE_SCRIPT


# ── Output helpers ─────────────────────────────────────────────────────────────

def show_video(path: str, width: int = 640):
    """Display output video inline (works in Colab and JupyterLab)."""
    if not os.path.exists(path):
        print(f"⚠️  Video not found: {path}")
        return
    size_mb = os.path.getsize(path) / 1_048_576
    print(f"\n🎬  Output video: {path}  ({size_mb:.1f} MB)")
    display(Video(path, embed=True, width=width))


def download_output_colab(path: str):
    """Trigger browser download in Colab."""
    if is_colab() and os.path.exists(path):
        from google.colab import files
        print(f"⬇️  Downloading {path} to your computer ...")
        files.download(path)


def summarise(model_name: str, output_path: str, start_time: float):
    """Print a summary block after generation."""
    elapsed = time.time() - start_time
    size_mb = os.path.getsize(output_path) / 1_048_576 if os.path.exists(output_path) else 0
    print(f"\n{'='*55}")
    print(f"  Model   : {model_name}")
    print(f"  Output  : {output_path}")
    print(f"  Size    : {size_mb:.1f} MB")
    print(f"  Time    : {elapsed:.1f} s  ({elapsed/60:.1f} min)")
    print(f"{'='*55}\n")
