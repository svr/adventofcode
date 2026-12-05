def apply(button, state):
    if button == 'bksp':
        return state // 10
    elif button == 'oct':
        return int(format(state, 'o'))
    elif button.isdecimal():
        return int(str(state) + button)
    elif button.startswith('*'):
        return state * int(button[1:])
    elif button.startswith('/'):
        return state // int(button[1:])
    elif '->' in  button:
        parts = button.split('->')
        state = int(str(state).replace(parts[0], parts[1]))
        return state

    raise ValueError(f"unknown button: {button}")


def step(button, state):
    result = apply(button, state)
    return result if result <= 9999 else state