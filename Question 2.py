def manage_bitmap():
    # 1. Take Inputs
    total_blocks = int(input("Enter total number of disk blocks: "))
    
    print("Enter the initial bitmap (0 for free, 1 for allocated) separated by spaces:")
    bitmap = list(map(int, input().split()))
    
    if len(bitmap) != total_blocks:
        print("Error: Bitmap length does not match total blocks!")
        return

    # 2. Handle Allocation Request
    req_blocks = int(input("\nEnter number of blocks to allocate: "))
    
    # Find free blocks (0s)
    free_indices = [i for i, val in enumerate(bitmap) if val == 0]
    
    if len(free_indices) >= req_blocks:
        # Allocate the first 'req_blocks' available free blocks
        allocated_indices = free_indices[:req_blocks]
        for index in allocated_indices:
            bitmap[index] = 1
        print(block_allocation_msg(allocated_indices))
        print(f"Bitmap after allocation: {bitmap}")
    else:
        print("Allocation Failed: Not enough free space available.")

    # 3. Handle Deallocation Request
    print("\nEnter block numbers to deallocate (separated by spaces), or press Enter to skip:")
    dealloc_input = input()
    if dealloc_input.strip():
        dealloc_blocks = list(map(int, dealloc_input.split()))
        for block in dealloc_blocks:
            if 0 <= block < total_blocks:
                bitmap[block] = 0
            else:
                print(f"Warning: Block {block} is out of bounds.")
        print(f"Bitmap after deallocation: {bitmap}")

def block_allocation_msg(indices):
    return f"Successfully allocated blocks at indices: {indices}"

if __name__ == "__main__":
    manage_bitmap()