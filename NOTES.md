# Tiny LIS Solution Notes

## Algorithm
O(N log N) patience sorting / binary search on tails:
- Maintain array `d` where `d[i]` = smallest tail value of an increasing subsequence of length `i+1`
- For each number `x`, find insertion point `j = bisect_left(d, x)` (strictly increasing)
- If `j == len(d)`, append `x`; else replace `d[j] = x`
- Answer is `len(d)`

## Performance
- Public examples: all 3 pass (100/100 score)
- p02-big (50,000 numbers): ~0.42s wall time on local machine
- Well within 4s limit even with 6x grader slowdown margin

## Code Size
- main.py: 351 bytes raw
- Compressed size: ~158 bytes (from grade-local)

## Potential Optimizations (for smaller size)
1. Remove `import os` by using `open('/input/'+__import__('os').listdir('/input')[0],'rb')` - saves ~8 bytes compressed
2. Use `*` unpacking trick: `t,*a=...` already used
3. Combine loops further - but readability suffers
4. Use `sys.stdin.buffer` if input were on stdin (but it's file-based)

## Risks
- Assumes exactly one file in `/input/` (per spec)
- Binary read/write avoids encoding issues
- Two runs must produce identical output (deterministic - satisfied)