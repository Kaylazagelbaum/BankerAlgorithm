import random
from proc import Proc

NUM_PROCS = 6              # How many concurrent processes
TOTAL_RESOURCES = 30       # Total resources in the system
MAX_PROC_RESOURCES = 13    # Highest amount of resources any process could need
ITERATIONS = 30            # How long to run the program


def main():
    # The list of processes:
    processes = []

    for i in range(NUM_PROCS):
        processes.append(Proc(MAX_PROC_RESOURCES - random.randint(0, 2)))  # small range for its max

    total_held_resources = 0  # NOTE: you are responsible for keeping this updated
                               # as you grant requests / processes finish below

    # Print status message before the initial iteration
    print("\n***** STATUS *****")
    print("Total Available:", TOTAL_RESOURCES - total_held_resources)
    for k in range(len(processes)):
        print("Process", k, "holds:", processes[k].get_held_resources(),
              ", max:", processes[k].get_max_resources(),
              ", claim:", processes[k].get_max_resources() - processes[k].get_held_resources())
    print("***** STATUS *****\n")

    # Run the simulation:
    for i in range(ITERATIONS):

        # loop through the processes and for each one get its request
        for j in range(len(processes)):
            # Get the request
            curr_request = processes[j].resource_request(TOTAL_RESOURCES - total_held_resources)

            # just ignore processes that don't ask for resources
            if curr_request == 0:
                continue

            # ***** KEEP THIS COMMENT IN YOUR FINAL SUBMISSION *****
            # Here you have to enter code to determine whether or not the request can be granted,
            # and then grant the request if possible. Remember to give output to the console
            # that indicates what the request is, and whether or not it's granted.
            # Remember to also keep total_held_resources updated as you grant requests
            # and as processes finish and relinquish resources.
            # ***** KEEP THIS COMMENT IN YOUR FINAL SUBMISSION *****

            elif curr_request < 0:
                total_held_resources += curr_request
                print(f"Process {j} finished and released {-curr_request} resources.")

            else:
                print(f"Process {j} requests {curr_request} resources")
                processes[j].add_resources(curr_request)
                now_available = TOTAL_RESOURCES - (total_held_resources + curr_request)
                if is_safe(processes, now_available):
                    total_held_resources += curr_request
                    print("Request granted.")
                else:
                    processes[j].add_resources(-curr_request)
                    print("Request denied")

            # At the end of each iteration, give a summary of the current status:
            print("\n***** STATUS *****")
            print("Total Available:", TOTAL_RESOURCES - total_held_resources)
            for k in range(len(processes)):
                print("Process", k, "holds:", processes[k].get_held_resources(),
                        ", max:", processes[k].get_max_resources(),
                        ", claim:", processes[k].get_max_resources() - processes[k].get_held_resources())
            print("***** STATUS *****\n")


# Check if granting the request is safe
def is_safe(processes, available_resources):
    job = available_resources
    finished = [False] * len(processes)
    working = True
    while working:
        working = False
        for i, proc in enumerate(processes):
            claim = proc.get_max_resources() - proc.get_held_resources()
            if not finished[i] and claim <= job:
                job += proc.get_held_resources()
                finished[i] = True
                working = True
    if False in finished:
        return False
    else:
        return True



if __name__ == "__main__":
    main()