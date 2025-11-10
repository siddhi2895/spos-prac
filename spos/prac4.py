# Practical 04 - Shortest Remaining Time First (SRTF) Scheduling Algorithm

def findWaitingTime(processes, n, wt):
    """
    Calculates the Waiting Time (WT) for all processes using SRTF logic.
    
    Processes are stored as: [Process ID, Burst Time, Arrival Time]
    """
    # rt = Remaining Time, initialized with the Burst Time
    rt = [0] * n
    for i in range(n):
        # processes[i][1] is the Burst Time
        rt[i] = processes[i][1] 

    complete = 0 # Counter for completed processes
    t = 0        # Current time (scheduler's clock)
    minm = 999999999 # A large number to find the minimum remaining time
    short = 0    # Index of the process with the shortest remaining time
    check = False # Flag to check if a process was found in the current time slot

    # Loop until all processes are complete
    while complete != n:
        # Find the process with the minimum remaining time that has arrived
        for j in range(n):
            # Check conditions:
            # 1. Has arrived (processes[j][2] <= t)
            # 2. Remaining time is less than current minimum (rt[j] < minm)
            # 3. Has time remaining (rt[j] > 0)
            if (processes[j][2] <= t) and (rt[j] < minm) and rt[j] > 0:
                minm = rt[j]
                short = j
                check = True

        # If no process is found (CPU is idle)
        if not check:
            t += 1
            continue

        # Reduce the remaining time of the selected process
        rt[short] -= 1
        
        # Update the minimum remaining time (This line seems redundant but is in the source)
        minm = rt[short] 
        
        # If the minimum remaining time becomes 0, reset minm for the next search
        if minm == 0:
            minm = 999999999

        # If the process has finished executing
        if rt[short] == 0:
            complete += 1
            check = False # Reset check for the next iteration
            fint = t + 1 # Completion time = current time + 1

            # Calculate Waiting Time (WT)
            # WT = Completion Time - Burst Time - Arrival Time
            # The source code is derived from: WT = fint - processes[short][1] - processes[short][2]
            # It appears the source code is calculating WT by: WT = fint - (Burst Time + Arrival Time) 
            # based on the provided logic: wt[short] = fint - (processes[short][1] + processes[short][2])
            wt[short] = fint - processes[short][1] - processes[short][2]
            
            # Ensure WT is not negative
            if wt[short] < 0:
                wt[short] = 0

        # Increment the time clock for the next time unit
        t += 1


def findTurnAroundTime(processes, n, wt, tat):
    """
    Calculates the Turn-Around Time (TAT) for all processes.
    TAT = Burst Time + Waiting Time
    """
    for i in range(n):
        # processes[i][1] is the original Burst Time
        tat[i] = processes[i][1] + wt[i]


def findavgTime(processes, n):
    """
    Calculates and prints the average waiting time and average turn-around time.
    """
    wt = [0] * n
    tat = [0] * n

    # Calculate Waiting Time and Turn-Around Time
    findWaitingTime(processes, n, wt)
    findTurnAroundTime(processes, n, wt, tat)

    # Print Header
    print("Processes Burst Time Waiting Time Turn-Around Time")

    total_wt = 0
    total_tat = 0

    # Calculate totals and print details
    for i in range(n):
        total_wt += wt[i]
        total_tat += tat[i]
        # processes[i][0] is Process ID, processes[i][1] is Burst Time
        print("", processes[i][0], "\t\t", processes[i][1], "\t\t", wt[i], "\t\t", tat[i])

    # Print Averages
    print("\nAverage waiting time = %.5f" % (total_wt / n))
    print("Average turn around time", total_tat / n)


if __name__ == "__main__":
    # Input data: [Process ID, Burst Time, Arrival Time]
    proc = [[1, 6, 1], [2, 8, 1], [3, 7, 2], [4, 3, 3]]
    n = 4  # Number of processes
    
    findavgTime(proc, n)