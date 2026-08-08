from __future__ import annotations

import json
from importlib.resources import as_file

import numpy as np

from crc_lnm_mcp.settings import package_asset


def test_runtime_parameter_loader_validates_complete_inventory() -> None:
    from crc_lnm_mcp.inference.model_loader import load_runtime_parameters

    manifest = json.loads(package_asset("model", "conversion_manifest.json").read_text("utf-8"))
    with as_file(package_asset("model", "model_runtime.npz")) as runtime_path:
        parameters = load_runtime_parameters(runtime_path, manifest)
    assert len(parameters) == 66
    assert sum(array.size for array in parameters.values()) == 763842
    assert all(array.dtype == np.float32 for array in parameters.values())
    assert all(np.isfinite(array).all() for array in parameters.values())
