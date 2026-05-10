#bitarray and mmh3 modules are required; further details in requirements.txt
from bitarray import bitarray
from mmh3 import mmh3_32

#bloomfilter function takes in size of bitarray
class bloomfilter:
    def __init__(bloom, bitarr=256):
        bloom.bitarr_size = bitarr
        bloom.bitarr = bitarray(bloom.bitarr_size)

    
    



