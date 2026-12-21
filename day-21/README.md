# Day 21: Trie prefix search

实现一个 Trie（前缀树），支持插入单词、完整单词查找 `search` 和前缀查找 `starts_with`。

做法：每个节点用字典保存子节点，并用 `is_end` 标记某个单词是否在此结束。插入和查找都沿字符逐层向下走，时间复杂度与单词长度成正比。

运行方法：

```bash
python3 day-21/trie.py
```
