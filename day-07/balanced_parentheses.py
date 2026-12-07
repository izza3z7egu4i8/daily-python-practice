"""Day 7: balanced parentheses checker using a stack.

Checks whether a string of brackets is properly balanced:
every opening bracket is closed by the matching type, in the
correct (LIFO) order. Non-bracket characters are ignored.
"""


def is_balanced(text: str) -> bool:
    """Return True if all brackets in `text` are properly balanced."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return not stack


def main() -> None:
    examples = [
        "([{}])",
        "def f(x): return [x * (x + 1)]",
        "([)]",
        "(((",
        "",
    ]
    for example in examples:
        print(f"{example!r:45} -> {is_balanced(example)}")


if __name__ == "__main__":
    main()


# Self-tests
assert is_balanced("()") is True
assert is_balanced("([{}])") is True
assert is_balanced("a + (b * [c - {d}])") is True
assert is_balanced("([)]") is False
assert is_balanced("(((") is False
assert is_balanced(")") is False
assert is_balanced("") is True
assert is_balanced("no brackets here") is True
