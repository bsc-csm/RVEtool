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
import pytest

from RVE_mesher.src.RVEmsh import validate_mesher_params


@pytest.fixture
def mesher_params():
    return {
        "gmshBinFile_path": "gmsh",
        "gmsh2alya_path": "gmsh2alya.pl",
        "h": 0.0002,
        "domain": "3D",
    }


@pytest.mark.parametrize("domain", ["2D", "3D"])
def test_accepts_supported_domain(mesher_params, domain):
    mesher_params["domain"] = domain
    validate_mesher_params(mesher_params)


def test_rejects_invalid_domain(mesher_params):
    mesher_params["domain"] = "3d"
    with pytest.raises(ValueError, match="Expected '2D' or '3D'"):
        validate_mesher_params(mesher_params)


@pytest.mark.parametrize("key", ["gmshBinFile_path", "gmsh2alya_path", "h", "domain"])
def test_rejects_missing_required_parameter(mesher_params, key):
    del mesher_params[key]
    with pytest.raises(ValueError, match=rf"Missing mesher input parameter\(s\): {key}$"):
        validate_mesher_params(mesher_params)
