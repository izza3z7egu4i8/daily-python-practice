# Day 7: Balanced Parentheses Checker (Stack)

Use a stack to check whether the brackets in a string are properly
balanced: every opening bracket `(`, `[`, `{` must be closed by the
matching type, in last-in-first-out order. Non-bracket characters are
ignored.

## How it works

- Scan the string left to right.
- Push each opening bracket onto the stack.
- On a closing bracket, pop the top of the stack; it must be the
  matching opener, otherwise the string is unbalanced.
- At the end the string is balanced only if the stack is empty.

## Run

```sh
python3 day-07/balanced_parentheses.py
```

The script prints a few examples and runs `assert` self-tests on import.
