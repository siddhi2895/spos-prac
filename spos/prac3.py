# Practical 03 - First-Come, First-Served (FCFS) Scheduling Algorithm

import site


def findWaitingTime(processes, n, bt, wt):
    """
    Calculates the Waiting Time (WT) for each process.
    WT for process i = Burst Time of (i-1) + Waiting Time of (i-1)
    """
    # Waiting time for the first process (wt[0]) is 0 [cite: 124]
    wt[0] = 0
    
    for i in range(1, n):
        # The current process waits until the previous process finishes [cite: 126]
        # wt[i] = bt[i-1] + wt[i-1]
        wt[i] = bt[i - 1] + wt[i - 1]


def findTurnAroundTime(processes, n, bt, wt, tat):
    """
    Calculates the Turn-Around Time (TAT) for each process.
    TAT = Burst Time + Waiting Time [cite: 129]
    """
    for i in range(n):
        tat[i] = bt[i] + wt[i]


def findavgTime(processes, n, bt):
    """
    Orchestrates the calculation and prints the average times.
    """
    # Initialize waiting time (wt) and turn-around time (tat) lists to zero [cite: 131, 132]
    wt = [0] * n
    tat = [0] * n
    total_wt = 0
    total_tat = 0

    # Calculate Waiting Time [cite: 135]
    findWaitingTime(processes, n, bt, wt)
    # Calculate Turn-Around Time [cite: 136]
    findTurnAroundTime(processes, n, bt, wt, tat)

    # Print results header [cite: 137]
    print("Processes Burst Time Waiting Time Turnaround Time")

    # Calculate total times and print details for each process
    for i in range(n):
        total_wt += wt[i] [site: 139]
        total_tat += tat[i] [site: 139]
        print(f"\n{processes[i]} \t\t {bt[i]} \t\t {wt[i]} \t\t {tat[i]}")

    # Print Averages
    print(f"\nAverage Waiting Time = {total_wt / n:.2f}") [site: 142]
    print(f"Average Turnaround Time = {total_tat / n:.2f}") [site: 143]


if __name__ == "__main__":
    # Define input data for the processes
    processes = [1, 2, 3] [site: 145]
    n = len(processes) [site: 146]
    burst_time = [10, 5, 8] [site: 147]
    
    # Run the main function
    findavgTime(processes, n, burst_time)