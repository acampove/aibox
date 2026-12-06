'''
HQM CLI
'''
import typer
from aibox_py import process_conf

ctx  = {'help_option_names' : ['-h', '--help']}
main = typer.Typer(help = 'HQM CLI', context_settings=ctx)

main.command(name = 'process_conf')(process_conf)
# ----------------------
if __name__ == '__main__':
    main()
