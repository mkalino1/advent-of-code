from common import input_as_string
from sympy import Symbol, Eq, linsolve

lines = input_as_string(__file__).splitlines()

symbols = set()
equations_x = []
equations_y = []

for line in lines:
    if 'is at' in line:
        origin, rest = line.split(' is at ')
        x, y = [int(el) for el in rest.split(',')]

        origin_sym = Symbol(origin)
        symbols.add(origin_sym)

        equations_x.append(Eq(origin_sym, x))
        equations_y.append(Eq(origin_sym, y))

    elif 'is between' in line:
        origin, rest = line.split(' is between ')
        a, b = rest.split(' and ')

        origin_sym, a_sym, b_sym = Symbol(origin), Symbol(a), Symbol(b)
        symbols.update((origin_sym, a_sym, b_sym))

        equations_x.append(Eq(a_sym + b_sym - 2 * origin_sym, 0))
        equations_y.append(Eq(a_sym + b_sym - 2 * origin_sym, 0))

    else:
        origin, rest = line.split(' is ')
        directions, source = rest.split(' from ')
        dx, dy = [int(el) for el in directions.split(',')]

        origin_sym, source_sym = Symbol(origin), Symbol(source)
        symbols.update((origin_sym, source_sym))

        equations_x.append(Eq(origin_sym - source_sym, dx))
        equations_y.append(Eq(origin_sym - source_sym, dy))

symbols = tuple(symbols)
x_index = symbols.index(Symbol('X'))
solution_x = next(iter(linsolve(equations_x, symbols)))
solution_y = next(iter(linsolve(equations_y, symbols)))
print(f'{solution_x[x_index]},{solution_y[x_index]}')