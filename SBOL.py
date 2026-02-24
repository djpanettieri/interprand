class SBOL_VM:
    def __init__(self):
        self.program = []
        self.op_stack = []
        self.call_stack = []
        self.var_space = {}
        self.label_space = {}
        self.line_pointer = 0
        self.length = 0
        self.running = True
        self.opcode_dict = {
        "IMPORT": self.import_,
        "LABEL": self.label,
        "PUSH": self.push,
        "LOAD": self.load,
        "POP": self.pop,
        "CLEAR": self.clear,
        "JMP": self.jmp,
        "JE0": self.je0,
        "JE1": self.je1,
        "CALL": self.call,
        "RETURN": self.ret,
        "ADD": self.add,
        "SUB": self.sub,
        "READ": self.read,
        "PRINTVAR": self.printvar,
        "PRINTSTR": self.printstr,
        "PRINTTOP": self.printtop,
        "NEWLINE": self.newline,
        "DEC": self.dec,
        "ASN": self.asn,
        "RMV": self.rmv,
        "HALT": self.halt
    }

    def import_(self, args):
        new_path = str(args[0]) + ".iol"
        print(f"Importing {new_path} ...")
        new_program = self.build(new_path)
        self.program += new_program


    def label(self, args):
        pass 

    def push(self, args):
        self.op_stack.append(args[0])

    def load(self, args):
        self.op_stack.append(self.var_space[args[0]])

    def pop(self, args):
        top = self.op_stack.pop()
        if args:
            self.var_space[args[0]] = top

    def clear(self, args):
        self.op_stack.clear()

    def jmp(self, args):
        self.line_pointer = self.label_space[args[0]]

    def je0(self, args):
        if self.op_stack[-1] == 0:
            self.jmp(args)

    def je1(self, args):
        if self.op_stack[-1] == 1:
            self.jmp(args)

    def call(self, args):
        self.call_stack.append(self.line_pointer)
        self.line_pointer = self.label_space[args[0]]

    def ret(self, args):
        self.line_pointer = self.call_stack.pop()

    def add(self, args):
        sum = 0
        sum += int(self.op_stack.pop())
        sum += int(self.op_stack.pop())
        self.op_stack.append(sum)

    def sub(self, args):
        diff = 0
        diff -= int(self.op_stack.pop())
        diff += int(self.op_stack.pop())
        self.op_stack.append(diff)

    def read(self, args):
        read = input("> ")
        self.op_stack.append(int(read))

    def printvar(self, args):
        print(self.var_space[args[0]], end="")

    def printstr(self, args):
        out = " ".join(args)
        print(out, end="")

    def printtop(self, args):
        print(self.op_stack[-1], end="")
        
    def newline(self, args):
        print()

    def dec(self, args):
        self.var_space[args[0]] = ""

    def asn(self, args):
        self.var_space[args[1]] = args[0]

    def rmv(self, args):
        self.var_space.pop(args[0])

    def halt(self, args):
        self.running = False
    
    ########################

    def update_label_space(self, program):
        ln = self.length
        for line in program:
            if line[0] == "LABEL":
                self.label_space[line[1]] = ln
            ln += 1
        self.length += len(program)

    def build(self, file_path):
        program = []
        file = open(file_path)
        for line in file:
            if line[0] != '$':
                current = line.strip().split(' ')
                if current[0] != '':
                    program.append(current)

        i = self.length
        for line in program:
            print(i, " ", line)
            i += 1

        
        self.update_label_space(program)
        return program

    def shutdown(self):
        self.program = []
        self.op_stack = []
        self.call_stack = []
        self.var_space = {}
        self.label_space = {}
        self.line_pointer = 0
        self.length = 0
        self.running = True


    def run(self, program):
        self.program = program
        print("\n\n")
        print("\n\n")

        self.running = True
        while self.running == True:
            line = self.program[self.line_pointer]
            self.opcode_dict[line[0]](line[1:])
            self.line_pointer += 1
        self.shutdown()
    


vm = SBOL_VM()
while True:
    print("\n\n\n\n")
    file_path = input("run program: ") + ".iol"

    program = vm.build(file_path)
    vm.run(program)