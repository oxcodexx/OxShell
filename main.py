
import os
import getpass
import shutil
import shlex

memory = {}

def get_value(value):
    if value in memory:
        value = memory[value]

    try:
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            raise ValueError

while True:
    try:
        raw = input('OmneX >>> ').strip()

        if not raw:
            continue

        cmd = shlex.split(raw)

        if not cmd:
            continue

        # Exit
        if cmd[0] == 'q':
            break

        # Variables
        elif len(cmd) >= 3 and cmd[1] == '=':
            var_name = cmd[0]
            var_value = ' '.join(cmd[2:])
            memory[var_name] = var_value

        # Echo
        elif cmd[0] == 'echo':
            if len(cmd) < 2:
                print()
            elif len(cmd) == 2 and cmd[1] in memory:
                print(memory[cmd[1]])
            else:
                print(' '.join(cmd[1:]))

        # Arithmetic
        elif len(cmd) == 3 and cmd[1] in ['+', '-', '*', '/', '//', '%', '**']:
            a = get_value(cmd[0])
            b = get_value(cmd[2])

            if cmd[1] == '+':
                print(a + b)
            elif cmd[1] == '-':
                print(a - b)
            elif cmd[1] == '*':
                print(a * b)
            elif cmd[1] == '/':
                print(a / b)
            elif cmd[1] == '//':
                print(a // b)
            elif cmd[1] == '%':
                print(a % b)
            elif cmd[1] == '**':
                print(a ** b)

        # Conditions
        elif cmd[0] == 'if' and len(cmd) == 4:
            a = get_value(cmd[1])
            b = get_value(cmd[3])

            operators = {
                '>': a > b,
                '<': a < b,
                '==': a == b,
                '!=': a != b,
                '>=': a >= b,
                '<=': a <= b
            }

            if cmd[2] in operators:
                print(operators[cmd[2]])
            else:
                print('Invalid operator')

        # For loop
        elif cmd[0] == 'for':
            if len(cmd) != 4 or cmd[2] != 'in' or not cmd[3].startswith('range(') or not cmd[3].endswith(')'):
                print('Usage: for i in range(5)')
                continue

            var = cmd[1]
            count = int(cmd[3][6:-1])

            for i in range(count):
                memory[var] = str(i)
                print(i)

        # Input
        elif cmd[0] == 'input':
            if len(cmd) < 2:
                print('Missing variable name')
                continue

            var_name = cmd[1]
            prompt = ' '.join(cmd[2:])
            memory[var_name] = input(prompt)

        # Length
        elif cmd[0] == 'len':
            if len(cmd) < 2:
                print('Missing argument')
                continue

            value = ' '.join(cmd[1:])

            if len(cmd) == 2 and cmd[1] in memory:
                value = memory[cmd[1]]

            print(len(value))

        # Type
        elif cmd[0] == 'type':
            if len(cmd) < 2:
                print('Missing variable name')
                continue

            value = cmd[1]

            if value not in memory:
                print('Variable not defined')
                continue

            value = memory[value]

            try:
                int(value)
                print('int')
            except ValueError:
                try:
                    float(value)
                    print('float')
                except ValueError:
                    print('str')

        # Delete variable
        elif cmd[0] == 'del':
            if len(cmd) < 2:
                print('Missing variable name')
                continue

            if cmd[1] in memory:
                del memory[cmd[1]]
            else:
                print('Variable does not exist')

        # Clear terminal
        elif cmd[0] == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')

        # List files
        elif cmd[0] == 'ls':
            for item in os.listdir():
                print(item)

        # Current directory
        elif cmd[0] == 'pwd':
            print(os.getcwd())

        # Change directory
        elif cmd[0] == 'cd':
            path = os.path.expanduser(cmd[1]) if len(cmd) > 1 else os.path.expanduser('~')

            if os.path.isdir(path):
                os.chdir(path)
            else:
                print('Path does not exist')

        # Create directory
        elif cmd[0] == 'mkdir':
            if len(cmd) < 2:
                print('Missing folder name')
                continue

            folder = cmd[1]

            if os.path.isdir(folder):
                print('Folder already exists')
            else:
                os.makedirs(folder)

        # Create file
        elif cmd[0] == 'touch':
            if len(cmd) < 2:
                print('Missing file name')
                continue

            file = cmd[1]

            if os.path.exists(file):
                print('Already exists')
            else:
                with open(file, 'x', encoding='utf-8'):
                    pass

        # Remove file
        elif cmd[0] == 'rm':
            if len(cmd) < 2:
                print('Missing file name')
                continue

            file = cmd[1]

            if os.path.isfile(file):
                os.remove(file)
            else:
                print('File does not exist')

        # Read file
        elif cmd[0] == 'cat':
            if len(cmd) < 2:
                print('Missing file name')
                continue

            file = cmd[1]

            if os.path.isfile(file):
                with open(file, 'r', encoding='utf-8') as f:
                    print(f.read())
            else:
                print('File not found')

        # User
        elif cmd[0] == 'whoami':
            print(getpass.getuser())

        # Copy file
        elif cmd[0] == 'cp':
            if len(cmd) < 3:
                print('Usage: cp source destination')
                continue

            old, new = cmd[1], cmd[2]

            if not os.path.isfile(old):
                print('Source file does not exist')
            elif os.path.exists(new):
                print('Destination already exists')
            else:
                shutil.copy2(old, new)

        else:
            print('Unknown command:', ' '.join(cmd))

    except KeyboardInterrupt:
        print('\nTerminal exit')
        break

    except EOFError:
        print('\nTerminal exit')
        break

    except IndexError:
        print('Missing argument')

    except KeyError as e:
        print('Variable not defined:', e)

    except ValueError:
        print('Invalid value')

    except ZeroDivisionError:
        print('Cannot divide by zero')

    except OSError as e:
        print('System error:', e)
