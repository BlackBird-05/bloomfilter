import math
from bitarray import bitarray
import mmh3
#check requirements.txt for more detailed info


class BloomFilter:
    def __init__(self, size=256, num_hashes=3):
        self.size = size
        self.num_hashes = num_hashes
        self.bits = bitarray(size)
        self.bits.setall(0)

    @classmethod
    def from_capacity(cls, expected_items, false_positive_rate=0.01):
        #Pick size and hash count for a target false-positive rate.
        m = math.ceil(-expected_items * math.log(false_positive_rate) / (math.log(2) ** 2))
        k = max(1, round((m / expected_items) * math.log(2)))
        return cls(size=m, num_hashes=k)

    def _indexes(self, item):
        for seed in range(self.num_hashes):
            yield mmh3.hash(item, seed, signed=False) % self.size

    def add(self, item):
        for i in self._indexes(item):
            self.bits[i] = 1

    def __contains__(self, item):
        return all(self.bits[i] for i in self._indexes(item))



