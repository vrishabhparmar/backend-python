"""
HashMap Implementation 

Hashmap is used to store key value pair
"""

class HashTable: 
    def __init__(self, size):
        # declare the size of the hashmap
        self.size = size
        # creates a list of empty list 
        # each serving as bucket to store key-value pair
        # multiple pairs can exist in each bucket 
        # enabling collision hadling using chaining
        self.hash_table = [[] for i in range(size)]

    # Insert or Update Key and Value
    def set_value(self, key, value):
        hash_key = hash(key) % self.size
        # bucket is a list
        bucket = self.hash_table[hash_key]

        for index, (record_key, _) in enumerate(bucket):
            # Update
            if record_key == key:
                bucket[index] = value
                return

        bucket.append((key, value))
    
    # get value for the key
    def get_value(self, key):
        hash_key = hash(key) % self.size
        bucket = self.hash_table[hash_key]

        for record_key, record_val in bucket:
            if record_key == key:
                return record_val
            
        return "No record found"
    
    # Delete 
    def delete_value(self, key):
        hash_key = hash(key) % self.size
        bucket = self.hash_table[bucket]

        for index, (record_key, _) in enumerate(bucket):
            if key == record_key:
                bucket.pop(index)
                return
            

    def __str__(self):
        return "".join(str(bucket) for bucket in self.hash_table)
    
ht = HashTable(3)

print(ht)

ht.set_value(10, 20)

print(ht)

print(ht.get_value(20))

        

