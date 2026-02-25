class SBOL_VM:
    def __init__(self):
        self.program = []
        self.op_stack = []
        self.call_stack = []
        self.var_space = {}
        self.label_space = {}
        self.line_pointer = 0
        self.current_opcode = ""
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
        
    def raise_error(self, arg, type): #add error checking for mistyped opcodes
        print("\n\nOperation halted:")
        print(f"\t{type} error @ Inst {self.line_pointer}; ", end='')

        if type == "io":
            print(f"Path {arg} not found in current directory.")
        elif type == "value":
            print(f"Stack must contain elements of type int.")
        elif type == "variable":
            print(f"Variable {arg} was not defined.")
        elif type == "operation":
            print(f"Cannot perform {self.current_opcode} on empty stack.")
        elif type == "goto":
            print(f"Label {arg} was not defined.")
        elif type == "fx-call":
            print(f"Function label {arg} was not defined.")
        elif type == "fx-return":
            print(f"Cannot return on empty call stack.")
        elif type == "arithmetic":
            print(f"Cannot perform {self.current_opcode} while stack length less than 2.")

        self.running = False

    def import_(self, args): #done
        try:
            new_path = str(args[0]) + ".iol"
            print(f"Importing {new_path} ...")
            new_program = self.build(new_path)
            self.program += new_program
        except:
            self.raise_error(new_path, "io")


    def label(self, args): #check if label already exists
        pass 

    def push(self, args): #done
        try:
            int(args[0])
        except:
            self.raise_error(args[0], "value")

        self.op_stack.append(args[0])


    def load(self, args): #done
        if args[0] in self.var_space:
            self.op_stack.append(self.var_space[args[0]])
        else:
            self.raise_error(args[0], "variable")

    def pop(self, args): #done
        print(f"len stack {len(self.op_stack)}")
        if len(self.op_stack) > 0:
            top = self.op_stack.pop()
            if args:
                self.var_space[args[0]] = top
        else:
            self.raise_error(None, "operation")

    def clear(self, args): #done
        self.op_stack.clear()

    def jmp(self, args): #done
        if args[0] in self.label_space:
            self.line_pointer = self.label_space[args[0]]
        else:
            self.raise_error(args[0], "goto")

    def je0(self, args): #done
        if len(self.op_stack) > 0:
            if self.op_stack[-1] == 0:
                self.jmp(args)
        else:
            self.raise_error(args[0], "operation")

    def je1(self, args): #done
        if len(self.op_stack) > 0:
            if self.op_stack[-1] == 1:
                self.jmp(args)
        else:
            self.raise_error(args[0], "operation")

    def call(self, args): #done
        if args[0] in self.label_space:
            self.call_stack.append(self.line_pointer)
            self.line_pointer = self.label_space[args[0]]
        else:
            self.raise_error(args[0], "fx-call")

    def ret(self, args): #done
        if len(self.call_stack) > 0:
            self.line_pointer = self.call_stack.pop()
        else:
            self.raise_error(args[0], "fx-return")

    def add(self, args): #done
        if len(self.op_stack) > 1:
            sum = 0
            sum += int(self.op_stack.pop())
            sum += int(self.op_stack.pop())
            self.op_stack.append(sum)
        else:
            self.raise_error(None, "arithmetic")

    def sub(self, args): #done
        if len(self.op_stack) > 1:
            diff = 0
            diff -= int(self.op_stack.pop())
            diff += int(self.op_stack.pop())
            self.op_stack.append(diff)
        else:
            self.raise_error(None, "arithmetic")

    def read(self, args): #done
        read = input("")
        self.push(read)

    def printvar(self, args): #check if variable exists
        print(f"{self.var_space[args[0]]} ", end="")

    def printstr(self, args): #done
        out = " ".join(args)
        print(f"{out} ", end="")

    def printtop(self, args): #check if stack is non-empty
        print(f"{self.op_stack[-1]} ", end="")
        
    def newline(self, args): #done
        print()

    def dec(self, args): #check if variable name already exists
        self.var_space[args[0]] = ""

    def asn(self, args): #check if variable exists and value is type int since it bypasses the stack for assignment
        self.var_space[args[1]] = args[0]

    def rmv(self, args): #check if variable exists
        self.var_space.pop(args[0])

    def halt(self, args):  #done
        self.running = False
    
    ########################

    def update_label_space(self, program):
        ln = self.length
        for line in program:
            if line[0] == "LABEL":
                self.label_space[line[1]] = ln
            ln += 1
        self.length += len(program)
        print(self.label_space)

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
            self.current_opcode = self.program[self.line_pointer][0]
            self.opcode_dict[line[0]](line[1:])
            self.line_pointer += 1
        self.shutdown()
    


vm = SBOL_VM()
while True:
    print("\n\n\n\n")
    file_path = input("run program: ") + ".iol"

    program = vm.build(file_path)
    vm.run(program)