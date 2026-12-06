'''
AIBOX CLI
'''
import typer

from cli import print_mounts
from cli import print_vars
from cli import print_network

ctx  = {'help_option_names' : ['-h', '--help']}
main = typer.Typer(help = 'AIBOX CLI', context_settings=ctx)
main.command(name = 'print_vars')(print_vars)
main.command(name = 'print_mounts')(print_mounts)
main.command(name = 'print_network')(print_network)

main()
