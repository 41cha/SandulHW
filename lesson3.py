def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fib(n-1) + fib(n-2)


bucket_sum = int(input("Enter a bucket sum: "))

if bucket_sum > 10000:
    cur_sum = bucket_sum * 0.15
    print(f'curr sum {bucket_sum}')

elif bucket_sum > 8000:
    cur_sum = bucket_sum * 0.10
    print(f'curr sum {cur_sum}')

elif bucket_sum > 5000:
    cur_sum = bucket_sum * 0.07
    print(f'curr sum {cur_sum}')

elif bucket_sum > 3000:
    cur_sum = bucket_sum * 0.05
    print(f'curr sum {cur_sum}')

else:
    cur_sum = bucket_sum
    print(f'curr sum {cur_sum}')



