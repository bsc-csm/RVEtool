#!/usr/bin/env python3
#
#  Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)
#
#  This file is part of RVEtool.
#
#  RVEtool is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  RVEtool is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with RVEtool. If not, see <https://www.gnu.org/licenses/>.
#
from pathlib import Path
import shutil
import subprocess
import sys

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = ROOT / "examples"
CASE = "RVE_0000"


def run_cli(directory, *args):
    return subprocess.run(
        [sys.executable, "-W", "error::SyntaxWarning", str(ROOT / "RVEtool.py"), *args],
        cwd=directory,
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_cli_help(tmp_path):
    result = run_cli(tmp_path, "--help")
    assert result.returncode == 0, result.stderr
    assert "--exp-file" in result.stdout


def test_invalid_domain_fails_before_creating_output(tmp_path):
    config = yaml.safe_load((EXAMPLES / f"{CASE}.yaml").read_text())
    config["RVE_mesher"]["domain"] = "3d"
    experiment = tmp_path / f"{CASE}.yaml"
    experiment.write_text(yaml.safe_dump(config))
    shutil.copyfile(EXAMPLES / f"{CASE}.npz", tmp_path / f"{CASE}.npz")

    result = run_cli(tmp_path, "-e", str(experiment))

    assert result.returncode != 0
    assert "Expected '2D' or '3D'" in result.stderr
    assert not (tmp_path / config["General"]["output_path"]).exists()


@pytest.mark.integration
def test_bundled_npz_generates_six_alya_decks(tmp_path):
    missing = [
        executable for executable in ("gmsh", "gmsh2alya.pl", "perl")
        if shutil.which(executable) is None
    ]
    if missing:
        pytest.fail(f"Required RVEtool dependencies missing from PATH: {', '.join(missing)}")

    result = run_cli(tmp_path, "-e", str(EXAMPLES / f"{CASE}.yaml"))

    assert result.returncode == 0, result.stdout + result.stderr
    output = tmp_path / "output" / CASE
    assert (output / "msh" / f"{CASE}_3d.msh").stat().st_size > 0
    for load in ("11", "22", "33", "23", "13", "12"):
        name = f"{CASE}-{load}"
        for suffix in (".dat", ".ker.dat", ".dom.dat", ".sld.dat"):
            assert (output / name / f"{name}{suffix}").stat().st_size > 0
