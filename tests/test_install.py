import shutil
import subprocess
import sysconfig
from importlib.metadata import distribution


def test_installation_provides_sdk_command(tmp_path, monkeypatch):
    metapackage = distribution("contree-cli")
    sdk = distribution("contree-sdk")
    assert not metapackage.entry_points.select(group="console_scripts")
    assert sdk.entry_points.select(group="console_scripts", name="contree")

    executable = shutil.which("contree", path=sysconfig.get_path("scripts"))
    assert executable is not None
    monkeypatch.setenv("CONTREE_HOME", str(tmp_path))
    result = subprocess.run(
        [executable, "--version"], check=True, capture_output=True, text=True
    )
    assert result.stdout.split()[0] == f"contree-sdk/{sdk.version}"
