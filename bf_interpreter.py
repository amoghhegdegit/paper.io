#!/usr/bin/env python3
"""
Brainfuck Interpreter
A simple interpreter to run Brainfuck programs
"""

import sys

class BrainfuckInterpreter:
    def __init__(self, memory_size=30000):
        self.memory = [0] * memory_size
        self.pointer = 0
        self.code = ""
        self.code_pointer = 0
        self.output = ""
        self.input_buffer = ""
        self.input_pointer = 0
        
    def load_program(self, filename):
        """Load a Brainfuck program from file"""
        try:
            with open(filename, 'r') as f:
                self.code = f.read()
            # Remove non-Brainfuck characters
            valid_chars = set('><+-.,[]')
            self.code = ''.join(c for c in self.code if c in valid_chars)
            return True
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
            return False
        except Exception as e:
            print(f"Error loading file: {e}")
            return False
    
    def set_input(self, input_string):
        """Set input for the program"""
        self.input_buffer = input_string
        self.input_pointer = 0
    
    def run(self):
        """Execute the Brainfuck program"""
        if not self.code:
            print("No program loaded.")
            return
        
        self.code_pointer = 0
        self.output = ""
        
        # Build jump table for brackets
        jump_table = self._build_jump_table()
        
        while self.code_pointer < len(self.code):
            command = self.code[self.code_pointer]
            
            if command == '>':
                self.pointer += 1
                if self.pointer >= len(self.memory):
                    self.memory.extend([0] * 1000)  # Extend memory if needed
            
            elif command == '<':
                self.pointer = max(0, self.pointer - 1)
            
            elif command == '+':
                self.memory[self.pointer] = (self.memory[self.pointer] + 1) % 256
            
            elif command == '-':
                self.memory[self.pointer] = (self.memory[self.pointer] - 1) % 256
            
            elif command == '.':
                self.output += chr(self.memory[self.pointer])
                print(chr(self.memory[self.pointer]), end='', flush=True)
            
            elif command == ',':
                if self.input_pointer < len(self.input_buffer):
                    self.memory[self.pointer] = ord(self.input_buffer[self.input_pointer])
                    self.input_pointer += 1
                else:
                    # No more input available, set to 0
                    self.memory[self.pointer] = 0
            
            elif command == '[':
                if self.memory[self.pointer] == 0:
                    self.code_pointer = jump_table[self.code_pointer]
            
            elif command == ']':
                if self.memory[self.pointer] != 0:
                    self.code_pointer = jump_table[self.code_pointer]
            
            self.code_pointer += 1
        
        print()  # New line after program execution
        return self.output
    
    def _build_jump_table(self):
        """Build a jump table for bracket matching"""
        jump_table = {}
        stack = []
        
        for i, command in enumerate(self.code):
            if command == '[':
                stack.append(i)
            elif command == ']':
                if stack:
                    start = stack.pop()
                    jump_table[start] = i
                    jump_table[i] = start
        
        return jump_table

def main():
    if len(sys.argv) != 2:
        print("Usage: python bf_interpreter.py <brainfuck_file>")
        sys.exit(1)
    
    interpreter = BrainfuckInterpreter()
    
    if interpreter.load_program(sys.argv[1]):
        print(f"Running Brainfuck program: {sys.argv[1]}")
        print("-" * 50)
        interpreter.run()
        print("-" * 50)
        print("Program execution completed.")
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()