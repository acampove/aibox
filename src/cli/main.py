'''
HQM CLI
'''
import typer
from cli import print_vars

ctx  = {'help_option_names' : ['-h', '--help']}
main = typer.Typer(help = 'HQM CLI', context_settings=ctx)

main.command(name = 'print_vars')(print_vars)
# ----------------------
if __name__ == '__main__':
    main()
