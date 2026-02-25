op_stack = []
call_stack = []
var_space = {}

line_pointer = 0

def index_labels(program):
    labels = {}
    i = 1
    for line in program:
        if line[0] == 'LABEL':
            labels[line[1]] = i
        i += 1

    
    
    return labels

def op_label(args):
    pass

def op_push(args):
    global line_pointer

    op_stack.append(args[0])

def op_load(args):
    global line_pointer
    print(args[0], " @ ", line_pointer)
    op_stack.append(var_space[args[0]])

def op_pop(args):
    global op_stack
    global line_pointer

    if not args[0]:
        return op_stack.pop()
    else:
        if len(op_stack) == 0:
                print("POP ERROR: STACK IS EMPTY @ LINE " + line_pointer)
                op_halt()
        else:
                var_space[args[0]] = op_stack.pop()

def op_clear():
    global op_stack

    op_stack = []

def op_jmp(args):
    global line_pointer
    global label_space

    if args[0]:
        line_pointer = label_space[args[0]]
    else:
        print("JMP ERROR: LABEL " + args[0] + " NOT FOUND @ LINE " + line_pointer)

def op_je0(args):
    global line_pointer
    global label_space


    if op_stack[-1] == 0:
        line_pointer = label_space[args[0]]

def op_je1(args):
    global line_pointer
    global label_space

    if op_stack[-1] == 1:
        line_pointer = label_space[args[0]]

def op_call(args):  #good
    global call_stack
    global line_pointer
    global label_space

    call_stack.append([args[0], line_pointer])
    line_pointer = label_space[args[0]]-1
    
def op_return(args):
    global line_pointer
    global call_stack

    line_pointer = call_stack.pop()[1]

def op_add(args):
    global op_stack

    op_add_sum = 0
    op_add_sum += int(op_stack.pop())
    op_add_sum += int(op_stack.pop())
    op_stack.append(op_add_sum)

def op_sub(args):
    global op_stack

    op_sub_diff = 0
    op_sub_diff += -int(op_stack.pop())
    op_sub_diff += int(op_stack.pop())
    op_stack.append(op_sub_diff)
    


def op_read(args):
    global op_stack

    val = input(">> ")
    op_stack.append(int(val))

def op_printvar(args):
    global var_space
    print(var_space[args[0]])

def op_printstr(args):
    for word in args:
        print(word, end=' ')
    print()

def op_printtop(args):
    global op_stack

    print(op_stack[-1])

def op_dec(args):
    global var_space
    global line_pointer

    name = args[0]
    var_space[name] = ""

def op_asn(args):
    global var_space
    global line_pointer

    var_space[args[0]] = args[1]

def op_rmv(args):
    global var_space
    global line_pointer
    del var_space[args[0]]

def op_halt(args):
    global line_pointer
    line_pointer = len(program)+1



##################################################################################
##################################################################################

def irr_run(program):
    print('running...')
    global line_pointer
    global opcode_dict
    i = 0
    ln = 0
    for line in program:
        print('\t', ln, ' ', *line, sep=' ')
        ln += 1
    print('\n\n')
    while line_pointer < len(program):
        line = program[line_pointer]
        opcode_dict[line[0]](line[1:])
        print()
        print("Iteration ", i, " [ins ", line_pointer,"]=================")
        print("OP_STACK: ", op_stack)
        print("VAR_SPACE: ", var_space)
        print("CALL_STACK: ", call_stack)
        print("PARSING: ", line[0])
        line_pointer += 1
        i += 1
    
    print("\n-- END OF LINE --")

##################################################################################
##################################################################################
    

while True:
    opcode_dict = {
        "LABEL": op_label,
        "PUSH": op_push,
        "LOAD": op_load,
        "POP": op_pop,
        "CLEAR": op_clear,
        "JMP": op_jmp,
        "JE0": op_je0,
        "JE1": op_je1,
        "CALL": op_call,
        "RETURN": op_return,
        "ADD": op_add,
        "SUB": op_sub,
        "READ": op_read,
        "PRINTVAR": op_printvar,
        "PRINTSTR": op_printstr,
        "PRINTTOP": op_printtop,
        "DEC": op_dec,
        "ASN": op_asn,
        "RMV": op_rmv,
        "HALT": op_halt
    }

    

    file_path = input("run program: ") + ".iol"
    program = []
    file = open(file_path)
    for line in file:
        if line[0] != '$':
            current = line.strip().split(' ')
            if current[0] != '':
                program.append(current)
    
    label_space = index_labels(program)
    print(str(label_space))
    irr_run(program)
    