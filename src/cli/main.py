'''
AIBOX CLI
'''
import typer

from cli import print_mounts
from cli import print_vars

ctx  = {'help_option_names' : ['-h', '--help']}
main = typer.Typer(help = 'AIBOX CLI', context_settings=ctx)
main.command(name = 'print_vars')(print_vars)
main.command(name = 'print_mounts')(print_mounts)

main()
