#main.py 

import grades
#Student Identity Configuration
LAST_NAME = "Manombaga"
STUDENT_ID ="TUPM-25-3683"

SEED_DIGIT = int(STUDENT_ID[-1])  
ID_SUM = sum(int(d) for d in STUDENT_ID if d.isdigit())
NAME_LENGTH = len (LAST_NAME)

#Generate student unique scores

scores = [ SEED_DIGIT * 10, ID_SUM % 100, NAME_LENGTH * 7]

average = grades.compute_average(scores)
grade = grades.assign_grade(average)
remark = grades.generate_remark(grade)

print ('=' * 40)
print(f"Student: {LAST_NAME}")
print(f"Student ID: {STUDENT_ID}")
print(f"Generated Scores: {scores}")
print(f"Average: {round(average, 2)}")
print(f"Grade; {grade}")
print(f"Remark: {remark}")
print("=" * 40)

# main.py
from access_control import audit_log, compute_access_level, validate_access

# User Inputs
SEED_NUM = 3
FAVORITE_ARTIST = "TJ"
CONTROL_NUM = max(1, SEED_NUM)

@audit_log
def execute_authorization_workflow():
    # 1. Compute Level
    level = compute_access_level(CONTROL_NUM)
    
    # 2. Validate against threshold
    decision = validate_access(level, CONTROL_NUM)
    
    # Displaying results for the Assessment Data table
    print(f"--- Assessment Data ---")
    print(f"CONTROL_NUM Used: {CONTROL_NUM}")
    print(f"FAVORITE_ARTIST Length: {len(FAVORITE_ARTIST)}")
    print(f"Computed Access Level: {level}")
    print(f"Threshold Applied: {CONTROL_NUM * 5}")
    print(f"Final Authorization Decision: {decision}")
    print(f"------------------------")

if __name__ == "__main__":
    execute_authorization_workflow()

# main.py
from signal_power import audit_log, signal_shutdown

# Required Inputs
SEED_NUM = 3
FAVORITE_ARTIST = "TJ"
CONTROL_NUM = max(1, SEED_NUM)

# Initialize: power = CONTROL_NUM + len(FAVORITE_ARTIST)
initial_power = CONTROL_NUM + len(FAVORITE_ARTIST)

# Apply the decorator to the function call via a wrapper or direct assignment
# Note: Since the manual asks to apply it to a decorator that logs, 
# we wrap the execution.
@audit_log
def run_simulation(p):
    return signal_shutdown(p)

if __name__ == "__main__":
    print(f"--- Recursive Shutdown Simulation ---")
    total_calls = run_simulation(initial_power)
    
    # Assessment Data Output
    print(f"\n--- Assessment Data ---")
    print(f"CONTROL_NUM Used: {CONTROL_NUM}")
    print(f"Initial Signal Strength: {initial_power}")
    print(f"Base Case Condition: power == 0")
    print(f"Total Recursive Calls: {total_calls}")

 # main.py
from media_engine import monitor, play_count_stream

# My Inputs
SEED_NUM = 3
FAVORITE_ARTIST = "TJ"
CONTROL_NUM = max(1, SEED_NUM)

# Formula from the lab: limit = CONTROL_NUM + length of artist name
limit = CONTROL_NUM + len(FAVORITE_ARTIST)

@monitor
def run_analytics():
    # Variables to track the data for the table
    counts = []
    total_plays = 0
    records_processed = 0
    
    # Using the generator from the other file
    for value in play_count_stream(limit):
        counts.append(value)
        total_plays = total_plays + value
        records_processed = records_processed + 1
        
    return counts, total_plays, records_processed

if __name__ == "__main__":
    # Run the function
    generated_counts, total, num_records = run_analytics()
    
    # Print results to fill in the lab manual
    print("\n--- Assessment Data ---")
    print(f"CONTROL_NUM Used: {CONTROL_NUM}")
    print(f"FAVORITE_ARTIST Used: {FAVORITE_ARTIST}")
    print(f"Computed Stream Limit: {limit}")
    print(f"Generated Play Counts: {generated_counts}")
    print(f"Total Plays: {total}")
    print(f"Number of Records Processed: {num_records}")