"""Day 1: palindrome check.

判断一个字符串在忽略大小写和非字母数字字符后，是否正读反读都一样。
"""


def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


assert is_palindrome("racecar") is True
assert is_palindrome("RaceCar") is True
assert is_palindrome("A man, a plan, a canal: Panama") is True
assert is_palindrome("hello") is False
assert is_palindrome("ab") is False
assert is_palindrome("") is True
assert is_palindrome("121") is True


if __name__ == "__main__":
    for text in ["racecar", "RaceCar", "A man, a plan, a canal: Panama", "hello"]:
        print(f"{text!r}: {is_palindrome(text)}")
