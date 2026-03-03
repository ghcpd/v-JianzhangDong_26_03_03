from typer.testing import CliRunner
from cli import cli


def test_cli_show_config():
    runner = CliRunner()
    result = runner.invoke(cli, ["show-config"])
    assert result.exit_code == 0