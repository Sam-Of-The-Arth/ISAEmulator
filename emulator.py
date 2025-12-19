class VirtualCPU:
    def __init__(self):
        self.registers = {'A': 0, 'B': 0, 'C': 0, 'D': 0}
        self.pc = 0
        self.memory = [0] * 256
        self.running = True

    def load_program(self, program):
        """Loads a list of bytes into memory"""
        for i, byte in enumerate(program):
            self.memory[i] = byte

    def run(self):
        print("--- CPU Started ---")
        while self.running:
            opcode = self.memory[self.pc]

            if opcode == 0x01:
                value = self.memory[self.pc + 1]
                self.registers['A'] = value
                self.pc += 2
                print(f"LOAD_VAL: Register A set to {value}")

            elif opcode == 0x02:
                self.registers['A'] = (self.registers['A'] + self.registers['B']) % 256
                self.pc += 1
                print(f"ADD: Register A is now {self.registers['A']}")

            elif opcode == 0x03:
                self.running = False
                print("HALT: Execution finished.")

            else:
                print(f"Unknown Opcode: {hex(opcode)}")
                break

my_program = [0x01, 10, 0x02, 0x03]

cpu = VirtualCPU()
cpu.registers['B'] = 10
cpu.load_program(my_program)
cpu.run()

print(f"Final Registers: {cpu.registers}")