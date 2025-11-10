# Practical 05 - Non-Preemptive Priority Scheduling Algorithm

totalprocess = 5

# Initialize 'proc' list to hold process data: 
# [Arrival Time, Burst Time, Priority, Process ID]
proc = []
for i in range(totalprocess):
    # 'l' temporarily holds the 4 attributes for each process
    l = []
    for j in range(4):
        l.append(0)
    proc.append(l)

def get_wt_time(wt):
    """
    Calculates the Waiting Time (WT) for each process.
    """
    # service time (the time a process starts executing)
    service = [0] * totalprocess
    
    # First process starts at time 0 (since it's the highest priority and assumed to arrive first/is first in sorted list)
    service[0] = 0
    wt[0] = 0

    for i in range(1, totalprocess):
        # Service time of the current process is the Service Time of the previous process 
        # plus the Burst Time of the previous process.
        # Note: proc[i-1][1] is the Burst Time of the previous process.
        service[i] = proc[i - 1][1] + service[i - 1]
        
        # Waiting Time = Service Time - Arrival Time (not explicitly used in this simplified WT calculation)
        # In this code, it appears WT is just set to the service time.
        wt[i] = service[i]
        
        # Ensures waiting time is not negative, though unlikely here
        if wt[i] < 0:
            wt[i] = 0

def get_tat_time(tat, wt):
    """
    Calculates the Turn-Around Time (TAT) for each process.
    TAT = Burst Time + Waiting Time
    """
    # Note: The line proc[i][0] + 1 appears incomplete or misplaced in the source[cite: 78].
    # The actual calculation for TAT is:
    for i in range(totalprocess):
        # proc[i][1] is the Burst Time
        tat[i] = proc[i][1] + wt[i]  # Correct TAT formula


def findgc():
    """
    Main function to orchestrate calculations and print the results.
    """
    wt = [0] * totalprocess
    tat = [0] * totalprocess
    wavg = 0  # Average Waiting Time
    tavg = 0  # Average Turn-Around Time

    # Calculate Waiting Time and Turn-Around Time based on the sorted process list
    get_wt_time(wt)
    get_tat_time(tat, wt)

    # stime = Start Time, ctime = Completion Time
    stime = [0] * totalprocess
    ctime = [0] * totalprocess
    
    # Initialize for the first process
    # The start time is typically 0, but the code initializes it to 1[cite: 90].
    stime[0] = 1 
    # Completion Time = Start Time + Turn-Around Time [cite: 91]
    ctime[0] = stime[0] + tat[0] 

    for i in range(1, totalprocess):
        # Start Time of current process = Completion Time of previous process
        stime[i] = ctime[i - 1] 
        # Completion Time = Start Time + Burst Time
        # The code uses: CTime = Start Time + TAT - WT, which simplifies to Start Time + Burst Time [cite: 94]
        ctime[i] = stime[i] + tat[i] - wt[i] 

    # Print Header
    print("Process_no\tStart_time\tComplete_time\tTurn_Around_Time\tWaiting_Time")

    # Calculate totals and print details for each process
    for i in range(totalprocess):
        wavg += wt[i]
        tavg += tat[i]
        # proc[i][3] is the Process ID (i+1)
        print(proc[i][3], "\t\t", stime[i], "\t\t", ctime[i], "\t\t", tat[i], "\t\t", wt[i])

    # Print Averages
    print("Average waiting time is", wavg / totalprocess)
    print("Average turnaround time:", tavg / totalprocess)


if __name__ == "__main__":
    # Input data for 5 processes
    arrivaltime = [1, 2, 3, 4, 5]
    bursttime = [3, 5, 1, 7, 4]
    # Priority values (Lower number usually means Higher Priority)
    priority = [3, 4, 1, 7, 8]

    # Populate the 'proc' list with input data
    for i in range(totalprocess):
        proc[i][0] = arrivaltime[i]  # Arrival Time
        proc[i][1] = bursttime[i]    # Burst Time
        proc[i][2] = priority[i]     # Priority
        proc[i][3] = i + 1           # Process ID

    # Sort the process list based on Priority (proc[i][2]) in ascending order
    # The source code uses: proc = sorted(proc, key=lambda x: x[2]) 
    proc = sorted(proc, key=lambda x: x[2])
    
    # Execute the scheduling calculation
    findgc()