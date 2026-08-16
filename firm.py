import time
from datetime import datetime

# SCHEDULE BASED ON YOUR IMAGE
SCHEDULE = ["08:00", "14:00", "20:00", "22:00"] 
MEDS = ["Pain Relief & Vitamin", "Calcium", "Antibiotic", "BP Control"]

def run_pill_box():
    print("--- ADVANCED SMART PILL SYSTEM RUNNING ---")
    print("Press Ctrl+C to safely shut down the system.")
    
    try:
        while True:
            now = datetime.now().strftime("%H:%M")
            
            if now in SCHEDULE:
                idx = SCHEDULE.index(now)
                print(f"\n[ALERT] {now} - Time for {MEDS[idx]}")
                print(f"Action: Opening Slot {idx+1}")
                # In a real build, this triggers the servo motor
                time.sleep(60) # Wait for minute to pass to avoid double-triggering
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n--- SYSTEM SHUT DOWN SAFELY ---")

if __name__ == "__main__":
    run_pill_box()