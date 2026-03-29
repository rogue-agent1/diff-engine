#!/usr/bin/env python3
"""Unified diff engine with LCS."""
import sys
def diff(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1,m+1):
        for j in range(1,n+1):
            dp[i][j] = dp[i-1][j-1]+1 if a[i-1]==b[j-1] else max(dp[i-1][j],dp[i][j-1])
    ops = []; i, j = m, n
    while i>0 or j>0:
        if i>0 and j>0 and a[i-1]==b[j-1]: ops.append((' ',a[i-1])); i-=1; j-=1
        elif j>0 and (i==0 or dp[i][j-1]>=dp[i-1][j]): ops.append(('+',b[j-1])); j-=1
        else: ops.append(('-',a[i-1])); i-=1
    for op, line in reversed(ops):
        if op != ' ': print(f"{op} {line}")
if __name__ == "__main__":
    diff(["the","quick","brown","fox"], ["the","fast","brown","dog"])
