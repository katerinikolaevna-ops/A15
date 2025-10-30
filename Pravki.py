def rod_cutting_verbose(n, prices):
    dp = [0] * (n + 1)
    cuts = [0] * (n + 1)

    print(f"Starting calculation for rod length = {n}")
    for i in range(1, n + 1):
        max_val = float('-inf')
        print(f"\nRod length: {i}")
        for j in range(1, i + 1):
            val = prices[j - 1] + dp[i - j]
            print(f"  Checking first cut length {j}: price {prices[j - 1]} + dp[{i - j}] = {dp[i - j]} -> total {val}")
            if val > max_val:
                max_val = val
                cuts[i] = j
                print(f"    => New best option so far: cut length {j}, revenue {val}")
        dp[i] = max_val
        print(f"Maximum revenue for length {i} = {dp[i]} with first cut length {cuts[i]}")

    # Reconstruct solution
    result = []
    length = n
    print("\nReconstructing optimal solution:")
    while length > 0:
        result.append(cuts[length])
        print(f"  Adding cut length {cuts[length]}, remaining length = {length - cuts[length]}")
        length -= cuts[length]

    return result
prices = [1,5,8,9,10,17,17,20]
res = rod_cutting_verbose(8, prices)
print("\nOptimal cuts:", res)