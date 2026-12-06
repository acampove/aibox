'''
AIBOX CLI
'''
import typer

from cli import add_mounts
from cli import add_vars
from cli import add_network

ctx  = {'help_option_names' : ['-h', '--help']}
main = typer.Typer(help = 'AIBOX CLI', context_settings=ctx)
main.command(name = 'print_vars')(add_vars)
main.command(name = 'print_mounts')(add_mounts)
main.command(name = 'print_network')(add_network)

main()
