import shlex



entrada = '-n "Marcos Silva" -i 18 -f'

args = shlex.split(entrada)

print(args)
