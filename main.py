import time
import threading

class TokenBucket:
    def __init__(self, rate, capacity):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity
        self.last_update = time.time()
        self.lock = threading.Lock()

    def consume(self, amount):
        with self.lock:
            current_time = time.time()
            elapsed_time = current_time - self.last_update
            self.last_update = current_time
            self.tokens = min(self.capacity, self.tokens + elapsed_time * self.rate)

            if self.tokens < amount:
                return False

            self.tokens -= amount
            return True

    def get_tokens(self):
        with self.lock:
            return self.tokens

# Misol
bucket = TokenBucket(rate=10, capacity=100)
print(bucket.get_tokens())  # 100

# 10 ta tokenni iste'mol qilish
print(bucket.consume(10))  # True
print(bucket.get_tokens())  # 90

# 100 ta tokenni iste'mol qilish
print(bucket.consume(100))  # False
print(bucket.get_tokens())  # 90
