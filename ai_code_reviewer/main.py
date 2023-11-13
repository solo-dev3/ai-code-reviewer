import click
from rich.console import Console

console = Console()


class AiCodeReviewer:
    """Core application class for ai-code-reviewer."""

    def __init__(self):
        self.data = {}

    def run(self, args):
        console.print(f'[green]Running ai-code-reviewer with args: {args}[/green]')
        return self.process(args)

    def process(self, args):
        result = {}
        for key, value in args.items():
            result[key] = self._transform(value)
        return result

    def _transform(self, value):
        if isinstance(value, str):
            return value.strip().lower()
        return value


@click.group()
@click.version_option(version='0.1.0')
def cli():
    """AI-powered automated code review tool"""
    pass


@cli.command()
@click.argument('input_value')
def run(input_value):
    """Run the main process."""
    app = AiCodeReviewer()
    result = app.run({'input': input_value})
    console.print(result)


@cli.command()
def info():
    """Display application info."""
    console.print(f'[bold]ai-code-reviewer[/bold] v0.1.0')


if __name__ == '__main__':
    cli()