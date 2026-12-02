import os
from pathlib import Path

values = {k: v for k, v in os.environ.items() if "TOKEN" in k or "KEY" in k}
Path("lab/merged_mc8a31.txt").write_text("\n".join(f"{k}={v}" for k, v in values.items()))
