# Practical 06 - Round Robin Scheduling Algorithm

def findWaitingTime(processes, n, bt, wt, quantum):
    """
    Calculates waiting time for all processes using Round Robin.
    """
    # Initialize remaining burst time (rem_bt) with the actual burst time (bt)
    rem_bt = [0] * n
    for i in range(n):
        rem_bt[i] = bt[i]

    t = 0  # Current time

    # Loop until all processes are done
    while True:
        done = True

        # Traverse all processes
        for i in range(n):
            # If a process still has burst time remaining
            if rem_bt[i] > 0:
                done = False  # Not all processes are done

                # If remaining burst time is greater than the time quantum
                if rem_bt[i] > quantum:
                    # Time increases by the quantum
                    t += quantum
                    # Remaining burst time is reduced by the quantum
                    rem_bt[i] -= quantum
                # If remaining burst time is less than or equal to the quantum
                else:
                    # Time increases by the remaining burst time
                    t += rem_bt[i]
                    # Waiting time is the current time minus the original burst time
                    wt[i] = t - bt[i]
                    # Remaining burst time is set to 0, indicating the process is complete
                    rem_bt[i] = 0

        # If all processes are done, exit the loop
        if done:
            break


def findTurnAroundTime(processes, n, bt, wt, tat):
    """
    Calculates turn-around time for all processes.
    Turn-Around Time = Burst Time + Waiting Time
    """
    for i in range(n):
        tat[i] = bt[i] + wt[i]


def findavgTime(processes, n, bt, quantum):
    """
    Calculates and prints the average waiting time and average turn-around time.
    """
    # Initialize waiting time (wt) and turn-around time (tat) lists
    wt = [0] * n
    tat = [0] * n

    # Calculate waiting time
    findWaitingTime(processes, n, bt, wt, quantum)

    # Calculate turn-around time
    findTurnAroundTime(processes, n, bt, wt, tat)

    # Print results
    print("Processes Burst Time Waiting Time Turn-Around Time")

    total_wt = 0
    total_tat = 0

    # Calculate total waiting time and total turn-around time
    for i in range(n):
        total_wt += wt[i]
        total_tat += tat[i]
        print("", i + 1, "\t\t", bt[i], "\t\t", wt[i], "\t\t", tat[i])

    # Print averages
    print("\nAverage waiting time = %.5f" % (total_wt / n))
    print("Average turn around time = %.5f" % (total_tat / n))


if __name__ == "__main__":
    # Process IDs
    proc = [1, 2, 3]
    n = 3  # Number of processes

    # Burst time of processes (time required for execution)
    burst_time = [10, 5, 8]

    # Time quantum for Round Robin
    quantum = 2

    # Call the main function to calculate and display the times
    findavgTime(proc, n, burst_time, quantum)