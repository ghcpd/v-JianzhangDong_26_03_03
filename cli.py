import typer
from app.core.config import get_settings
from app.services.token_service import TokenService

cli = typer.Typer()


@cli.command()
def show_config():
    settings = get_settings()
    typer.echo(settings.app_name)


@cli.command()
def generate_token(value: str):
    token = TokenService().generate(value)
    typer.echo(token)


if __name__ == "__main__":
    cli()