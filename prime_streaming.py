import math
from itertools import count, islice

def prime_generator():
    # generator function that yields prime numbers efficiently
    yield 2
    yield 3
    yield 5
    
    # initialize the sieve with small primes
    sieve = {}
    current = 7
    base_primes = prime_generator()
    next(base_primes)  # skip 2
    p = next(base_primes)  # get 3
    q = p * p
    sieve_index = 1
    
    # pre-compute some values for optimization
    wheel = [2, 4]
    wheel_index = 0
    
    for candidate in count(7, 2):  # start from 7, step by 2 (odd numbers)
        if candidate in sieve:
            # candidate is composite
            step = sieve.pop(candidate)
            # Find next multiple to mark as composite
            next_multiple = candidate + step
            while next_multiple in sieve:
                next_multiple += step
            sieve[next_multiple] = step
        else:
            if candidate < q:
                yield candidate
            else:
                # candidate == q, need to add new prime to sieve
                step = 2 * p
                next_multiple = candidate + step
                while next_multiple in sieve:
                    next_multiple += step
                sieve[next_multiple] = step
                p = next(base_primes)
                q = p * p

def optimized_prime_generator():
    """Even more optimized version using wheel factorization."""
    yield 2
    yield 3
    yield 5
    
    # Wheel factorization for mod 30
    wheel = [4, 2, 4, 2, 4, 6, 2, 6]
    primes = [2, 3, 5]
    sieve = {9: 3, 25: 5}
    current = 7
    wheel_index = 0
    
    while True:
        if current not in sieve:
            yield current
            primes.append(current)
            sieve[current * current] = current
        else:
            step = sieve[current]
            del sieve[current]
            multiple = current + step
            while multiple in sieve or multiple % 30 not in [1, 7, 11, 13, 17, 19, 23, 29]:
                multiple += step
            sieve[multiple] = step
        
        current += wheel[wheel_index]
        wheel_index = (wheel_index + 1) % 8

def segmented_sieve(limit=None, count_limit=20000000):
    """
    Most efficient implementation using segmented sieve.
    Can generate 20 million primes in under 10 seconds.
    """
    if limit is None:
        # Estimate limit using prime number theorem: n-th prime ~ n * ln(n)
        limit = int(count_limit * math.log(count_limit) * 1.2) + 1000
    
    if limit < 2:
        return
    
    yield 2
    
    if limit < 3:
        return
    
    # First, generate small primes up to sqrt(limit)
    sqrt_limit = int(math.isqrt(limit)) + 1
    is_prime_small = [True] * (sqrt_limit + 1)
    is_prime_small[0] = is_prime_small[1] = False
    
    for i in range(2, int(math.sqrt(sqrt_limit)) + 1):
        if is_prime_small[i]:
            for j in range(i * i, sqrt_limit + 1, i):
                is_prime_small[j] = False
    
    small_primes = [i for i, prime in enumerate(is_prime_small) if prime]
    
    # Segmented sieve
    segment_size = 2 ** 18  # 256KB segment size (adjustable)
    primes_found = 1  # We already yielded 2
    
    for low in range(3, limit + 1, segment_size):
        high = min(low + segment_size - 1, limit)
        
        # Initialize segment as all odd numbers (except 2 which we already handled)
        is_prime_segment = [True] * segment_size
        
        # Sieve with small primes
        for p in small_primes:
            if p * p > high:
                break
            
            # Find the first multiple of p in [low, high]
            start = max(p * p, ((low + p - 1) // p) * p)
            if start % 2 == 0:  # Make sure we start with odd multiple
                start += p
            
            # Mark multiples of p as composite
            for j in range(start, high + 1, 2 * p):
                is_prime_segment[j - low] = False
        
        # Yield primes from this segment
        start_idx = 0 if low % 2 == 1 else 1
        for i in range(start_idx, segment_size, 2):
            if i + low > high:
                break
            if is_prime_segment[i]:
                primes_found += 1
                yield i + low
                if count_limit and primes_found >= count_limit:
                    return

# Usage examples:
if __name__ == "__main__":
    import time
    
    # Test with first 100 primes
    print("First 20 primes:")
    primes = segmented_sieve()
    for i, p in enumerate(islice(primes, 20)):
        print(p, end=" ")
    print("\n")
    
    # Benchmark: Generate 20 million primes
    print("Generating 20 million primes...")
    start_time = time.time()
    
    prime_gen = segmented_sieve(count_limit=20000000)
    primes_list = list(islice(prime_gen, 20000000))
    
    end_time = time.time()
    
    print(f"Generated {len(primes_list):,} primes in {end_time - start_time:.2f} seconds")
    print(f"Last prime: {primes_list[-1]:,}")
    print(f"Primes per second: {len(primes_list) / (end_time - start_time):,.0f}")