"""
Cache System with LRU Policy
Group G065 - February 7, 2026

Implementation combines hash table and doubly linked list to achieve O(1) operations.
Hash table provides fast lookups, linked list maintains access order for LRU eviction.
"""


class Node:
    """Node in the doubly linked list"""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """
    LRU Cache using hash table for O(1) access and doubly linked list for ordering.
    Head points to most recently used, tail points to least recently used.
    """

    def __init__(self, capacity):
        """Initialize cache with specified capacity"""
        self.capacity = capacity
        self.cache = {}  # maps key to node
        self.head = None  # most recently used
        self.tail = None  # least recently used
        self.evicted_items = []

    def _move_to_front_recursive(self, node, is_first_call=True):
        """
        Recursive algorithm to move accessed node to front of list.
        First call removes node from current position, second call inserts at head.
        """
        if node == self.head:
            return

        if is_first_call:
            # Remove from current position
            if node.prev:
                node.prev.next = node.next
            if node.next:
                node.next.prev = node.prev
            else:
                self.tail = node.prev

            self._move_to_front_recursive(node, False)
        else:
            # Insert at head
            node.next = self.head
            node.prev = None
            if self.head:
                self.head.prev = node
            self.head = node

            if self.tail is None:
                self.tail = node

    def _remove_tail(self):
        """Remove least recently used item from cache"""
        if not self.tail:
            return None

        removed_key = self.tail.key
        removed_value = self.tail.value

        if self.tail.prev:
            self.tail.prev.next = None
            self.tail = self.tail.prev
        else:
            self.head = None
            self.tail = None

        return (removed_key, removed_value)

    def get(self, key):
        """
        Retrieve value and move node to front since it was just accessed.
        Returns None if key doesn't exist.
        """
        if key not in self.cache:
            return None

        node = self.cache[key]
        self._move_to_front_recursive(node)
        return node.value

    def put(self, key, value):
        """
        Iterative algorithm for inserting items into cache.
        Updates existing keys, evicts LRU item when at capacity, then inserts at front.
        """
        # Update existing key
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self._move_to_front_recursive(node)
            return

        # Evict if at capacity
        if len(self.cache) >= self.capacity:
            removed = self._remove_tail()
            if removed:
                removed_key, removed_value = removed
                del self.cache[removed_key]
                self.evicted_items.append(removed_key)

        # Insert new node at front
        new_node = Node(key, value)
        self.cache[key] = new_node

        new_node.next = self.head
        new_node.prev = None

        if self.head:
            self.head.prev = new_node
        self.head = new_node

        if self.tail is None:
            self.tail = new_node

    def get_cache_state(self):
        """Return current cache contents from most to least recent"""
        result = []
        current = self.head
        while current:
            result.append((current.key, current.value))
            current = current.next
        return result

    def get_evicted_items(self):
        """Return list of evicted keys"""
        return self.evicted_items


def parse_input_file(filename):
    """Parse input file to extract capacity and operations"""
    with open(filename, 'r') as f:
        lines = f.readlines()

    capacity = 0
    operations = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if line.startswith('Cache Capacity:'):
            capacity = int(line.split(':')[1].strip())
        elif line.startswith('Operations:'):
            ops_str = line.split(':', 1)[1].strip()
            ops_list = ops_str.split('),')

            for op in ops_list:
                op = op.strip()
                if not op:
                    continue

                if not op.endswith(')'):
                    op = op + ')'

                if op.startswith('PUT'):
                    content = op[4:-1]
                    parts = content.split(',')
                    if len(parts) == 2:
                        key, value = parts
                        operations.append(('PUT', key.strip(), int(value.strip())))
                elif op.startswith('GET'):
                    key = op[4:-1]
                    operations.append(('GET', key.strip(), None))

    return capacity, operations


def write_output_file(filename, cache_state, evicted):
    """Write final cache state and evicted items to output file"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("Final Cache State (Most Recent -> Least Recent): ")

        if cache_state:
            state_str = " -> ".join([item[0] for item in cache_state])
            f.write(state_str)
        else:
            f.write("Empty")

        f.write("\n")

        f.write("Evicted: ")
        if evicted:
            evicted_str = ", ".join(evicted)
            f.write(evicted_str)
        else:
            f.write("None")
        f.write("\n")


def main():
    """Main execution function"""
    input_file = 'inputPS11.txt'
    output_file = 'outputPS11.txt'

    try:
        capacity, operations = parse_input_file(input_file)
        cache = LRUCache(capacity)

        print(f"LRU Cache System - Capacity: {capacity}")
        print("=" * 50)

        for op in operations:
            if op[0] == 'PUT':
                key, value = op[1], op[2]
                print(f"PUT({key}, {value})")
                cache.put(key, value)
                state = cache.get_cache_state()
                print(f"  Cache: {' -> '.join([item[0] for item in state])}")
            elif op[0] == 'GET':
                key = op[1]
                value = cache.get(key)
                print(f"GET({key}) = {value}")
                state = cache.get_cache_state()
                print(f"  Cache: {' -> '.join([item[0] for item in state])}")

        print("=" * 50)

        final_state = cache.get_cache_state()
        evicted = cache.get_evicted_items()

        print("\nFinal Results:")
        print(f"Cache State: {' -> '.join([item[0] for item in final_state])}")
        print(f"Evicted Items: {', '.join(evicted) if evicted else 'None'}")

        write_output_file(output_file, final_state, evicted)
        print(f"\nOutput written to {output_file}")

    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()





