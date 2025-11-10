from queue import Queue

def pageFaults(incomingStream, n, frames):
    """
    Calculates the number of page faults and simulates the FIFO page replacement process.

    Args:
        incomingStream (list): The sequence of page requests.
        n (int): The length of the incoming stream.
        frames (int): The number of available memory frames.

    Returns:
        int: The total number of page faults.
    """
    print("Incoming \t pages")
    
    # 's' is a set used to quickly check if a page is currently in memory (frames)
    s = set()
    
    # 'queue' is used to maintain the order of pages in the memory frames (FIFO order)
    queue = Queue()
    
    page_faults = 0
    
    for i in range(n):
        # 1. Page is NOT in memory AND there is space (frames are not full)
        if incomingStream[i] not in s:
            if len(s) < frames:
                s.add(incomingStream[i])
                page_faults += 1
                queue.put(incomingStream[i])
            
            # 2. Page is NOT in memory AND there is NO space (frames are full)
            else:
                # FIFO logic: Remove the element that has been in memory the longest (front of the queue)
                val = queue.queue[0]  # Get the oldest page (but don't remove yet)
                queue.get()           # Remove the oldest page from the queue
                s.remove(val)         # Remove the oldest page from the set (memory)
                
                # Add the new page
                s.add(incomingStream[i])
                queue.put(incomingStream[i])
                page_faults += 1
        
        # 3. Page IS in memory (Page Hit) - no action needed for FIFO
        else:
            # The original code provided in the source does not explicitly handle
            # a page hit other than by skipping the fault/replacement logic.
            # In pure FIFO, a hit doesn't change the queue order.
            pass
        
        # Printing the current state of the frames (pages in queue)
        print(incomingStream[i], end="\t\t")
        for q_item in queue.queue:
            print(q_item, end="\t")
        print()
        
    return page_faults

if __name__ == "__main__":
    # The stream of page requests
    incomingStream = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1]
    n = len(incomingStream)
    frames = 3  # The number of available physical memory frames
    
    page_faults = pageFaults(incomingStream, n, frames)
    
    # Calculate hits: Hits = Total Pages - Page Faults
    hits = n - page_faults 
    
    print("\nPage Faults:", page_faults)
    print("Hit:", hits)