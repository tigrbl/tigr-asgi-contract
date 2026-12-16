from __future__ import annotations
import subprocess
import sys
from zipfile import ZipFile

import yaml
from pathlib import Path
from tigr_asgi_contract import Binding, Channel, Direction, Framing

ROOT = Path(__file__).resolve().parents[2]

def test_python_bindings_match_contract() -> None:
    data = yaml.safe_load((ROOT / "contract" / "bindings.yaml").read_text(encoding="utf-8"))
    names = set(data["bindings"].keys())
    enum_values = {item.value for item in Binding}
    assert names == enum_values


def test_python_classification_enums_match_contract() -> None:
    channels = yaml.safe_load((ROOT / "contract" / "channels.yaml").read_text(encoding="utf-8"))
    directions = yaml.safe_load((ROOT / "contract" / "directions.yaml").read_text(encoding="utf-8"))
    framings = yaml.safe_load((ROOT / "contract" / "framing.yaml").read_text(encoding="utf-8"))

    assert {item.value for item in Channel} == set(channels["channels"])
    assert {item.value for item in Direction} == set(directions["directions"])
    assert {item.value for item in Framing} == set(framings["framings"])


def test_artifacts_wheel_from_sdist_matches_contract(tmp_path: Path) -> None:
    # With no format flags, uv builds an sdist and then builds its wheel from it.
    subprocess.run(
        [
            "uv", "build", str(ROOT / "packages/artifacts-py"),
            "--python", sys.executable, "--out-dir", str(tmp_path),
        ],
        cwd=tmp_path,
        check=True,
    )
    (wheel,) = tmp_path.glob("*.whl")
    prefix = "tigr_contract_artifacts/_contract/"
    contract = ROOT / "contract"
    expected = {
        path.relative_to(contract).as_posix(): path.read_bytes()
        for path in contract.rglob("*")
        if path.is_file()
    }
    with ZipFile(wheel) as archive:
        actual = {
            name.removeprefix(prefix): archive.read(name)
            for name in archive.namelist()
            if name.startswith(prefix) and not name.endswith("/")
        }
    assert actual == expected
