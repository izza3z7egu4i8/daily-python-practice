# Day 23: KMP string matching

实现 KMP 字符串匹配：先为模式串建 LPS 表（最长相等真前缀与真后缀），
扫描文本时失配就按 LPS 回退模式串指针，文本指针永不回退，整体 O(n + m)。
`kmp_search` 返回模式串在文本中的全部起始下标（包含重叠匹配）。

## 运行

```bash
python3 day-23/kmp_search.py
```

输出 `all tests passed` 表示自测通过。
