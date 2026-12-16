from __future__ import annotations
from pathlib import Path
from setuptools import setup
from setuptools.command.build_py import build_py as _build_py
from setuptools.command.sdist import sdist as _sdist
import shutil

PACKAGE = Path(__file__).resolve().parent
# A source archive has no surrounding monorepo.
SRC = PACKAGE / "contract"
if not SRC.is_dir():
    SRC = PACKAGE.parent.parent / "contract"


class sdist(_sdist):
    def make_release_tree(self, base_dir, files):
        super().make_release_tree(base_dir, files)
        shutil.copytree(SRC, Path(base_dir) / "contract")


class build_py(_build_py):
    def run(self):
        target = Path(self.build_lib) / "tigr_contract_artifacts" / "_contract"
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(SRC, target)
        super().run()

setup(cmdclass={"build_py": build_py, "sdist": sdist})
