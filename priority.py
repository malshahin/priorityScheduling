# PRIORITY SCHEDULING (NON-PREEMPTIVE)

# DISPLAY THE INPUT AFTER TAKING FROM USERS           
def displayInput(processList,priorityList,burstList,arrivalList,process):
    print("\n\n\t\tDISPLAY DATA AFTER INPUTING")
    print("=" * 66)
    print(f"|{'Process ID':^15}|{'Arrival Time':^15}|{'Burst Time':^15}|{'Priority':^15}|")
    print("=" * 66)
    for i in range(process):
        print(f"|{processList[i]:^15}|{arrivalList[i]:^15}|{burstList[i]:^15}|{priorityList[i]:^15}|")
        print("-" * 66)

            

# DISPLAY THE OUTPUT AFTER COMPLETING THE ALGORITHM IN EXECUTION ORDER
def displayOutput(processList, waitingList, turnaroundList, finishList, startList, totalWaiting, totalTurnaround, gantt):
    print("\n\n")
    print("=" * 85)
    print(f"|{'Process ID':^15}|{'Start Time':^15}|{'Finish Time':^15}|{'Waiting Time':^15}|{'Turnaround Time':^20}|")
    print("=" * 85)

    for p, s, f in gantt:
        if p == "IDLE":  # skip idle in the table
            continue
        idx = processList.index(p)  # find original index to fetch waiting & turnaround
        print(f"|{p:^15}|{startList[idx]:^15}|{finishList[idx]:^15}|{waitingList[idx]:^15}|{turnaroundList[idx]:^20}|")
        print("-" * 85)

    print(f"\nTotal Waiting Time     : {totalWaiting:^10.2f}")
    print(f"Average Waiting Time   : {totalWaiting/len(processList):^10.2f}")
    print(f"Total Turnaround Time  : {totalTurnaround:^10.2f}")
    print(f"Average Turnaround Time: {totalTurnaround/len(processList):^10.2f}")


# INPUT TAKING FUNCTION FROM USER
def takingInput(processList,priorityList,burstList,arrivalList,process):
    print("\nEnter details for each process:")
    print("Note: Lower priority number means higher priority (1 is highest)")
    print("-" * 60)
    for i in range(process):
        processList[i] = f"P{i+1}"
        print(f"\nProcess {processList[i]}:")
        priorityList[i] = int(input(f"Enter the priority for process {processList[i]}     : "))
        arrivalList[i]  = int(input(f"Enter the arrival time for process {processList[i]} : "))
        burstList[i]    = int(input(f"Enter the burst time for process {processList[i]}   : "))


# PRIORITY WISE SCHEDULING ALGORITHM (NON-PREEMPTIVE)
def priorityAlgorithm(processList,priorityList,burstList,arrivalList,process):
    waitingList = [0] * process
    turnaroundList = [0] * process
    startList = [0] * process
    finishList = [0] * process
    totalWaiting = 0
    totalTurnaround = 0
    currentTime = 0
    completed = [False] * process
    completedCount = 0

    gantt = []  # for Gantt chart (process, start, finish)

    while completedCount < process:
        # Find all available processes at current time
        idx = -1
        highestPriority = float('inf')

        for i in range(process):
            if (not completed[i]) and (arrivalList[i] <= currentTime):
                # Choose the process with highest priority
                if priorityList[i] < highestPriority:
                    highestPriority = priorityList[i]
                    idx = i
                # If same priority → choose the one with smaller burst
                elif priorityList[i] == highestPriority and burstList[i] < burstList[idx]:
                    idx = i

        if idx == -1:
            # No process has arrived yet → CPU idle
            gantt.append(("IDLE", currentTime, currentTime+1))
            currentTime += 1
            continue

        # Start time
        startList[idx] = currentTime

        # Finish time
        finishList[idx] = currentTime + burstList[idx]

        # Turnaround time
        turnaroundList[idx] = finishList[idx] - arrivalList[idx]

        # Waiting time
        waitingList[idx] = turnaroundList[idx] - burstList[idx]

        # Update totals
        totalWaiting += waitingList[idx]
        totalTurnaround += turnaroundList[idx]

        # Update Gantt chart
        gantt.append((processList[idx], startList[idx], finishList[idx]))

        # Update current time
        currentTime = finishList[idx]

        # Mark as completed
        completed[idx] = True
        completedCount += 1

    return waitingList,turnaroundList,finishList,startList,totalWaiting,totalTurnaround,gantt


# GANTT CHART DISPLAY
def displayGanttChart(gantt):
    print("\n\nGANTT CHART:")
    print("-" * 60)

    # Calculate width for each block (5 spaces minimum)
    block_widths = [max(len(p), 5) for p, s, f in gantt]

    # Print process names
    print("|", end="")
    for i, (p, s, f) in enumerate(gantt):
        print(f" {p:^{block_widths[i]}} |", end="")
    print()

    # Print timeline
    timeline = ""
    current_pos = 0
    for i, (p, s, f) in enumerate(gantt):
        width = block_widths[i] + 3  # include spaces
        timeline += f"{s:<{width}}"
        current_pos += width
    # Add the last finish time
    timeline += f"{gantt[-1][2]}"
    print(timeline)



# EXAMPLE FUNCTION
def runExample():
    print("\n\nRUNNING EXAMPLE WITH PREDEFINED DATA:")
    print("=" * 60)
    
    process = 4
    processList = ["P1", "P2", "P3", "P4"]
    priorityList = [2, 1, 3, 1]
    burstList = [6, 8, 7, 3]
    arrivalList = [0, 1, 2, 3]
    
    displayInput(processList,priorityList,burstList,arrivalList,process)
    
    waitingList, turnaroundList, finishList, startList, totalWaiting, totalTurnaround, gantt = priorityAlgorithm(processList, priorityList, burstList, arrivalList, process)
    
    displayOutput(processList,waitingList,turnaroundList,finishList,startList,totalWaiting,totalTurnaround,process)
    displayGanttChart(gantt)


# MAIN FUNCTION
if __name__ == "__main__":
    while True:
        print("\n" + "="*60)
        print("\t\tPRIORITY SCHEDULING ALGORITHM")
        print("="*60)
        print("1. Enter your own processes")
        print("2. Run example")
        print("3. Exit")
        
        while True:
            try:
                choice = int(input("\nEnter your choice (1-3): "))
                if choice in [1, 2, 3]:
                    break
                else:
                    print("Please enter 1, 2, or 3.")
            except ValueError:
                print("Please enter a valid number.")
        
        if choice == 1:
            # User input mode
            while True:
                try:
                    process = int(input("\nHow many processes ? "))
                    
                    if process > 0:
                        break
                    else:
                        print("Less than 0 is not acceptable.")
                except ValueError:
                    print("Please enter a valid number.")
            
            # Defining Lists
            processList  = [None] * process
            priorityList = [None] * process
            burstList    = [None] * process
            arrivalList  = [None] * process
            
            takingInput(processList,priorityList,burstList,arrivalList,process)
            displayInput(processList,priorityList,burstList,arrivalList,process)
            
            # Confirm before processing
            confirm = input("\nProceed with scheduling? (y/n): ").lower().strip()
            if confirm in ['y', 'yes']:
                waitingList, turnaroundList, finishList, startList, totalWaiting, totalTurnaround, gantt = priorityAlgorithm(processList,priorityList, burstList, arrivalList, process)
                displayOutput(processList, waitingList, turnaroundList, finishList, startList, totalWaiting, totalTurnaround, gantt)
                displayGanttChart(gantt)
            else:
                print("Scheduling cancelled.")
                
        elif choice == 2:
            # Example mode
            runExample()
            
        elif choice == 3:
            # Exit
            print("\nThank you for using Priority Scheduler!")
            break
        
        # Ask if user wants to continue
        while True:
            continue_choice = input("\nDo you want to run another simulation? (y/n): ").lower().strip()
            if continue_choice in ['y', 'yes', 'n', 'no']:
                break
            print("Please enter 'y' for yes or 'n' for no.")
        
        if continue_choice in ['n', 'no']:
            print("\nThank you for using Priority Scheduler!")
            break
