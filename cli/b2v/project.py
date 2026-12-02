"""Project folder, fal key loading, cost estimates and the spend ledger with a hard budget."""
import json
import os
import threading
from pathlib import Path

# USD, checked against fal pricing 2026-12-02. Estimates; fal bills the exact amount.
H3_PER_S = {"480P": 0.05, "768P": 0.08, "1080P": 0.16}
FIXED = {  # endpoint prefix -> (unit, price)
    "minimax/h3": ("second_by_res", None),
    "blackforestlabs/flux-3": ("image", 0.05),
    "elevenlabs/tts": ("kchar", 0.08),
    "elevenlabs/music": ("minute", 0.60),
    "fal-ai/whisper": ("call", 0.01),
}


def load_env(start: Path) -> None:
    """FAL_KEY from the environment, else the nearest .env.local at or above start."""
    if os.environ.get("FAL_KEY"):
        return
    for d in [start, *start.parents]:
        f = d / ".env.local"
        if f.exists():
            for line in f.read_text().splitlines():
                if "=" in line and not line.lstrip().startswith("#"):
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
            if os.environ.get("FAL_KEY"):
                return


def estimate(endpoint: str, args: dict) -> float:
    for prefix, (unit, price) in FIXED.items():
        if endpoint.startswith(prefix):
            if unit == "second_by_res":
                return H3_PER_S.get(str(args.get("resolution", "768P")).upper(), 0.08) * float(args.get("duration", 5))
            if unit == "image":
                return price * int(args.get("num_images", 1))
            if unit == "kchar":
                return price * len(str(args.get("text", ""))) / 1000
            if unit == "minute":
                return price * float(args.get("music_length_ms", 30000)) / 60000
            return price
    return 0.10  # unknown endpoint: a conservative placeholder, checked against the budget like the rest


class Project:
    _lock = threading.Lock()

    def __init__(self, root: Path):
        self.root = root.resolve()
        load_env(self.root)

    @classmethod
    def find(cls, ref: str | None) -> "Project":
        start = Path(ref or ".").expanduser().resolve()
        for d in [start, *start.parents]:
            if (d / "project.json").exists():
                return cls(d)
        raise SystemExit(f"no project.json at or above {start}: run `b2v init <dir>` first")

    @property
    def cfg(self) -> dict:
        return json.loads((self.root / "project.json").read_text())

    def set(self, **kv) -> None:
        cfg = self.cfg
        cfg.update(kv)
        (self.root / "project.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))

    def path(self, rel: str | Path) -> Path:
        p = Path(rel)
        return p if p.is_absolute() else self.root / p

    def read(self, rel: str, default=None):
        f = self.path(rel)
        if not f.exists():
            if default is not None:
                return default
            raise SystemExit(f"{rel} missing in {self.root}")
        return json.loads(f.read_text())

    @property
    def cache(self) -> Path:
        return self.path(".cache")

    @property
    def spent(self) -> float:
        return self.read("ledger.json", default={"total_usd": 0.0})["total_usd"]

    @property
    def budget(self) -> float | None:
        return self.cfg.get("budget_usd")

    def check_budget(self, usd: float) -> None:
        if self.budget is None:
            raise SystemExit("no budget set: show the user `b2v quote`, ask which tier, then `b2v quote --set <tier>`")
        if self.spent + usd > self.budget + 1e-9:
            raise SystemExit(f"over budget: spent ${self.spent:.2f} + this ${usd:.2f} > budget ${self.budget}. "
                             f"Ask the user before raising it with `b2v quote --budget N`.")

    def spend(self, item: str, usd: float) -> None:
        with self._lock:
            led = self.read("ledger.json", default={"total_usd": 0.0, "items": []})
            led["items"].append({"item": item, "usd": round(usd, 4)})
            led["total_usd"] = round(led["total_usd"] + usd, 4)
            self.path("ledger.json").write_text(json.dumps(led, indent=2))
