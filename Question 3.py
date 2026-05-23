def fcfs(requests, head):
    current_head = head
    seek_sequence = []
    total_seek_time = 0
    
    for req in requests:
        seek_sequence.append(req)
        total_seek_time += abs(req - current_head)
        current_head = req
        
    return seek_sequence, total_seek_time

def sstf(requests, head):
    queue = requests.copy()
    current_head = head
    seek_sequence = []
    total_seek_time = 0
    
    while queue:
        # Find the request closest to the current head position
        closest_req = min(queue, key=lambda x: abs(x - current_head))
        seek_sequence.append(closest_req)
        total_seek_time += abs(closest_req - current_head)
        current_head = closest_req
        queue.remove(closest_req)
        
    return seek_sequence, total_seek_time

def scan(requests, head, disk_size):
    current_head = head
    seek_sequence = []
    total_seek_time = 0
    
    # Split requests into left (lower) and right (higher) directions
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]
    
    # Sort them (SCAN usually goes to 0 first, or to the end. Let's go towards 0 first)
    left.sort(reverse=True) # e.g., 40, 20, 10
    right.sort()            # e.g., 60, 70, 90
    
    # Move Left towards 0
    for req in left:
        seek_sequence.append(req)
        total_seek_time += abs(req - current_head)
        current_head = req
        
    # Standard SCAN must hit the boundary (0) if there are requests on the other side
    if right:
        total_seek_time += abs(0 - current_head)
        current_head = 0
        
    # Move Right towards the end
    for req in right:
        seek_sequence.append(req)
        total_seek_time += abs(req - current_head)
        current_head = req
        
    return seek_sequence, total_seek_time

# Main Execution
if __name__ == "__main__":
    req_queue = list(map(int, input("Enter disk requests (separated by space): ").split()))
    initial_head = int(input("Enter initial head position: "))
    size = int(input("Enter total disk size: "))
    
    # Run Algorithms
    fcfs_seq, fcfs_time = fcfs(req_queue, initial_head)
    sstf_seq, sstf_time = sstf(req_queue, initial_head)
    scan_seq, scan_time = scan(req_queue, initial_head, size)
    
    # Display Results
    print("\n--- RESULTS ---")
    print(f"FCFS Sequence: {fcfs_seq} | Total Seek Time: {fcfs_time}")
    print(f"SSTF Sequence: {sstf_seq} | Total Seek Time: {sstf_time}")
    print(f"SCAN Sequence: {scan_seq} | Total Seek Time: {scan_time}")
    
    # Compare
    results = {"FCFS": fcfs_time, "SSTF": sstf_time, "SCAN": scan_time}
    best = min(results, key=results.get)
    print(f"\nBest Performing Algorithm: {best} (Lowest Seek Time: {results[best]})")