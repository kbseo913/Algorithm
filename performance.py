import time

sizes = [1000, 10000, 100000, 1000000]

for n in sizes:
    start = time.perf_counter()

    total = 0
    for i in range(n):
        total += i


    end = time.perf_counter()

    print("데이터 크기:", n)
    print("실행 시간:", end - start)
    print()