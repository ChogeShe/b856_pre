import re

# patterns

NUM = "^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+\-]?\d+)?"
UNIT = "^[a-zA-Z\u0080-\uFFFF]+"

OP = "^[\\*/\\^]"

def parse(expr):
    expr = expr.strip()
    parts = []
    while len(expr)>0:
        match = ""
        for reg in [NUM, UNIT, OP]:
            if match := re.match(reg, expr):
                break
        if match:
            parts.append(expr[:match.end()])
            expr = expr[match.end():].strip()
        elif expr[0] == '(':
            # Find the matching closing parenthesis by counting depth
            depth = 1
            i = 1
            while i < len(expr) and depth > 0:
                if expr[i] == '(':
                    depth += 1
                elif expr[i] == ')':
                    depth -= 1
                i += 1
            if depth != 0:
                print("ERROR: unmatched parenthesis")
                return False
            parts.append(parse(expr[1:i-1]))
            expr = expr[i:].strip()
        else:
            print("ERROR")
            return False

    return parts

INT = "^[+-]?\d+([eE][+\-]?\d+)?$"

def readfile(filename):
    units = []
    properties = []
    
    with open(filename, encoding='utf-8') as f:
        properties = f.readline().strip().split(',')
        for line in f:
            if not line.strip():
                continue
            spline = line.split(',')
            unit = {}
            for i in range(len(properties)):
                item = spline[i].strip()
                if re.match(INT, item):
                    item = int(item)
                elif item.isnumeric():
                    item = float(item)
                elif item == '':
                    item = 0
                unit[properties[i]] = item
            units.append(unit)

    return properties, units


