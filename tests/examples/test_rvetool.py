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
    config = yaml.safe_load((EXAMPLES / f"{CASE}_3d_separate_load.yaml").read_text())
    config["RVE_mesher"]["domain"] = "3d"
    experiment = tmp_path / f"{CASE}.yaml"
    experiment.write_text(yaml.safe_dump(config))
    shutil.copyfile(EXAMPLES / f"{CASE}.npz", tmp_path / f"{CASE}.npz")

    result = run_cli(tmp_path, "-e", str(experiment))

    assert result.returncode != 0
    assert "Expected '2D' or '3D'" in result.stderr
    assert not (tmp_path / config["General"]["output_path"]).exists()


@pytest.fixture
def meshing_tools():
    missing = [
        executable for executable in ("gmsh", "gmsh2alya.pl", "perl")
        if shutil.which(executable) is None
    ]
    if missing:
        pytest.fail(f"Required RVEtool dependencies missing from PATH: {', '.join(missing)}")

def assert_alya_deck(directory, name):
    for suffix in (".dat", ".ker.dat", ".dom.dat", ".sld.dat"):
        assert (directory / f"{name}{suffix}").stat().st_size > 0


@pytest.mark.integration
@pytest.mark.parametrize("dimension", ["2d", "3d"])
@pytest.mark.parametrize("mode", ["multi", "separate"])
def test_bundled_npz_generates_alya_decks(tmp_path, meshing_tools, dimension, mode):
    example = f"{CASE}_{dimension}_{mode}_load"
    experiment = EXAMPLES / f"{example}.yaml"
    config = yaml.safe_load(experiment.read_text())
    loads = ("11", "22", "12") if dimension == "2d" else ("11", "22", "33", "23", "13", "12")

    result = run_cli(tmp_path, "-e", str(experiment))

    assert result.returncode == 0, result.stdout + result.stderr
    output = tmp_path / "output" / example / CASE
    assert (output / "msh" / f"{CASE}_{dimension}.msh").stat().st_size > 0
    load_directories = {path.name for path in output.glob(f"{CASE}-*") if path.is_dir()}
    if mode == "separate":
        assert load_directories == {f"{CASE}-{load}" for load in loads}
        for load in loads:
            name = f"{CASE}-{load}"
            assert_alya_deck(output / name, name)
    else:
        assert not load_directories
        assert_alya_deck(output, CASE)
        kernel = (output / f"{CASE}.ker.dat").read_text()
        data = kernel.split("SHAPE_DEFINITION", 1)[1].split("END_SHAPE_DEFINITION", 1)[0].split()
        width = 5 if dimension == "2d" else 10
        assert int(data[0]) == len(loads) + 1
        assert len(data[1:]) == width * (len(loads) + 1)
        times = [float(value) for value in data[1::width]]
        solver = config["RVE_solver"]
        expected_times = [index * solver["tinc"] for index in range(len(loads) + 1)]
        assert times == pytest.approx(expected_times)
        assert times[-1] == pytest.approx(solver["tf"])
        if dimension == "3d":
            strain = solver["eps"]
            shear = data[2 + 4 * width:1 + 5 * width]
            assert list(map(float, shear)) == pytest.approx([0, strain, 0, strain, 0, 0, 0, 0, 0])
