def main():
    n = int(input())
    a = [True] * 45001
    a[0] = a[1] = False
    p = 2
    while p*p <= 45000:
        if a[p]:
            q = p*p
            while q <= 45000:
                a[q] = False
                q = q + p
        p += 1
    b = [i for i in range(2,45001) if a[i]] 
    for k in range(len(b)):
        if n % b[k] == 0:
            print(n//b[k])
            break
if __name__ == "__main__":
    main()