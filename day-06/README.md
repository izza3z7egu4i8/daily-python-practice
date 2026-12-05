# Day 6: Word Frequency Counter

Count how often each word appears in a text, ignoring case and punctuation.

## How it works

- `re.findall(r"[a-z0-9]+", text.lower())` splits the text into lowercase words.
- `collections.Counter` tallies each word.
- Results are sorted by count (descending), then alphabetically for ties.
- `top_n(text, n)` returns the n most frequent words.

## Run it

```bash
python3 day-06/word_frequency.py
```

## Self-test

The script includes `assert` checks (`_self_test()`) that run when the file is executed:

- `"The cat sat on the mat. The cat slept"` counts `the` twice and `cat` twice.
- Punctuation and mixed case do not create separate entries.
- `top_n` returns the requested number of most frequent words.
