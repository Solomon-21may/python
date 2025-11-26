class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0

def fcfs_scheduling(processes):
    """
    First-Come First-Served Scheduling Algorithm
    """
    # Sort processes by arrival time
    processes.sort(key=lambda x: x.arrival_time)
    
    current_time = 0
    
    for process in processes:
        # If current time is less than arrival time, jump to arrival time
        if current_time < process.arrival_time:
            current_time = process.arrival_time
        
        # Set completion time
        process.completion_time = current_time + process.burst_time
        
        # Calculate turnaround time and waiting time
        process.turnaround_time = process.completion_time - process.arrival_time
        process.waiting_time = process.turnaround_time - process.burst_time
        
        # Update current time
        current_time = process.completion_time
    
    return processes

def calculate_averages(processes):
    """Calculate average turnaround and waiting times"""
    total_turnaround = sum(p.turnaround_time for p in processes)
    total_waiting = sum(p.waiting_time for p in processes)
    
    avg_turnaround = total_turnaround / len(processes)
    avg_waiting = total_waiting / len(processes)
    
    return avg_turnaround, avg_waiting

def print_gantt_chart(processes):
    """Print a simple Gantt chart"""
    print("\nGantt Chart:")
    print("-" * 50)
    
    for process in processes:
        print(f"| P{process.pid} ", end="")
    
    print("|")
    print("-" * 50)
    
    # Print timeline
    current_time = 0
    print("0", end="")
    for process in processes:
        if current_time < process.arrival_time:
            current_time = process.arrival_time
        current_time += process.burst_time
        print(f"    {current_time}", end="")
    print()

def display_results(processes):
    """Display the scheduling results in a table format"""
    print("\nFCFS Scheduling Results:")
    print("=" * 80)
    print(f"{'Process':<8} {'Arrival':<8} {'Burst':<8} {'Completion':<12} {'Turnaround':<12} {'Waiting':<8}")
    print("-" * 80)
    
    for process in processes:
        print(f"P{process.pid:<7} {process.arrival_time:<8} {process.burst_time:<8} "
              f"{process.completion_time:<12} {process.turnaround_time:<12} {process.waiting_time:<8}")
    
    avg_tat, avg_wt = calculate_averages(processes)
    print("-" * 80)
    print(f"{'Average':<8} {'':<8} {'':<8} {'':<12} {avg_tat:<12.2f} {avg_wt:<8.2f}")

# Example usage and testing
def main():
    # Test case 1: Basic example
    print("FCFS Scheduling Algorithm Implementation")
    print("=" * 50)
    
    # Create processes: (PID, Arrival Time, Burst Time)
    processes = [
        Process(1, 0, 5),
        Process(2, 1, 3),
        Process(3, 2, 8),
        Process(4, 3, 6)
    ]
    
    # Run FCFS scheduling
    scheduled_processes = fcfs_scheduling(processes)
    
    # Display results
    display_results(scheduled_processes)
    print_gantt_chart(scheduled_processes)
    
    # Test case 2: Processes with different arrival times
    print("\n" + "="*50)
    print("Test Case 2: Processes with varying arrival times")
    print("="*50)
    
    processes2 = [
        Process(1, 2, 5),
        Process(2, 0, 3),
        Process(3, 4, 8),
        Process(4, 1, 6)
    ]
    
    scheduled_processes2 = fcfs_scheduling(processes2)
    display_results(scheduled_processes2)
    print_gantt_chart(scheduled_processes2)

# Advanced version with more features
class AdvancedFCFS:
    def __init__(self):
        self.processes = []
    
    def add_process(self, pid, arrival_time, burst_time):
        self.processes.append(Process(pid, arrival_time, burst_time))
    
    def schedule(self):
        return fcfs_scheduling(self.processes)
    
    def reset(self):
        self.processes = []
    
    def analyze_performance(self):
        if not self.processes:
            print("No processes to analyze.")
            return
        
        scheduled = self.schedule()
        avg_tat, avg_wt = calculate_averages(scheduled)
        
        print("\nPerformance Analysis:")
        print(f"Average Turnaround Time: {avg_tat:.2f}")
        print(f"Average Waiting Time: {avg_wt:.2f}")
        print(f"Throughput: {len(scheduled)/scheduled[-1].completion_time:.2f} processes per unit time")
        
        # CPU utilization
        total_burst = sum(p.burst_time for p in scheduled)
        total_time = scheduled[-1].completion_time
        cpu_utilization = (total_burst / total_time) * 100
        print(f"CPU Utilization: {cpu_utilization:.2f}%")

if __name__ == "__main__":
    # Run basic examples
    main()
    
    # Demonstrate advanced version
    print("\n" + "="*50)
    print("Advanced FCFS Scheduler Demo")
    print("="*50)
    
    scheduler = AdvancedFCFS()
    scheduler.add_process(1, 0, 10)
    scheduler.add_process(2, 1, 5)
    scheduler.add_process(3, 2, 8)
    scheduler.add_process(4, 3, 2)
    
    scheduled = scheduler.schedule()
    display_results(scheduled)
    scheduler.analyze_performance()