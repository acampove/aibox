'''
AIBOX CLI
'''
import typer

from .loader import add_mounts
from .loader import add_vars
from .loader import add_network

ctx  = {'help_option_names' : ['-h', '--help']}
main = typer.Typer(help = 'AIBOX CLI', context_settings=ctx)
main.command(name = 'add_vars'   )(add_vars)
main.command(name = 'add_mounts' )(add_mounts)
main.command(name = 'add_network')(add_network)

main()
