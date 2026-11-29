def main():
    n,m = map(int,input().split())
    a = list(map(int,input().split()))
    dp = []
    for i in range(n+1):
        row = []
        for j in range(m+1):
            row.append(0)
        dp.append(row)
    dp[0][0] = 1
    for i in range(1,n+1):
        lim = a[i-1]
        for j in  range(m+1):
            for k in range(min(lim,j)+1):
                dp[i][j] += dp[i-1][j-k]
                dp[i][j] %= 1000007
    print(dp[n][m])
if __name__ == "__main__":
    main()