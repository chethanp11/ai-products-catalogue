def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_primes(limit):
    return [n for n in range(2, limit) if is_prime(n)]

def test_is_prime():
    assert not is_prime(0)
    assert not is_prime(1)
    assert is_prime(2)
    assert is_prime(3)
    assert not is_prime(4)
    assert is_prime(5)

def test_generate_primes():
    assert generate_primes(1) == []
    assert generate_primes(10) == [2, 3, 5, 7]
    assert generate_primes(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert generate_primes(22) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert generate_primes(0) == []

if __name__ == "__main__":
    test_is_prime()
    test_generate_primes()