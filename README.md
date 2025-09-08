# Paper.io Game in Brainfuck

A simple ASCII version of the popular Paper.io game implemented entirely in Brainfuck programming language.

## What is this?

This is a basic representation of Paper.io written in Brainfuck, one of the most minimalistic programming languages. The program displays:

- The game title "PAPER.IO"
- A simple 5x5 ASCII game board with borders
- A player character 'X' positioned in the center
- Basic game layout structure

## How to run

1. You'll need a Brainfuck interpreter to run this code
2. Popular online interpreters:
   - https://copy.sh/brainfuck/
   - https://www.dcode.fr/brainfuck-language
   - https://sange.fi/esoteric/brainfuck/impl/interp/i.html

3. Copy the contents of `paperio.bf` into the interpreter
4. Run the program to see the ASCII game board

## Expected Output

```
PAPER.IO

+++++
+   +
+ X +
+   +
+++++
```

## About Brainfuck

Brainfuck is an esoteric programming language with only 8 commands:
- `>` increment the data pointer
- `<` decrement the data pointer  
- `+` increment the byte at the data pointer
- `-` decrement the byte at the data pointer
- `.` output the byte at the data pointer
- `,` input a byte and store it at the data pointer
- `[` jump forward to the command after the matching `]` if the byte at the data pointer is zero
- `]` jump back to the command after the matching `[` if the byte at the data pointer is nonzero

## Limitations

Due to the constraints of Brainfuck, this is a static representation rather than a fully interactive game. Creating a complete interactive Paper.io game in Brainfuck would require significantly more complex code and input handling capabilities.

## File Structure

- `paperio.bf` - The main Brainfuck source code
- `README.md` - This documentation file

Enjoy exploring this unique implementation of Paper.io in one of the world's most challenging programming languages!