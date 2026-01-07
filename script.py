import pandas as pd
import io

def get_longest_mission(file_path):
    """
    Parses a messy log file and finds the mission with the longest duration.
    """
    # 1. Pre-process the file
    clean_lines = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if '|' in line and not line.strip().startswith('#'):
                clean_lines.append(line)

    # 2. Define Headers
    headers = [
        "Date", "Mission ID", "Destination", "Status", 
        "Crew Size", "Duration (days)", "Success Rate", "Security Code"
    ]

    # 3. Load into Pandas
    df = pd.read_csv(
        io.StringIO(''.join(clean_lines)), 
        sep='|', 
        names=headers,
        engine='python'
    )

    # 4. Data Cleaning
    df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

    # 5. Type Enforcement
    df['Duration (days)'] = pd.to_numeric(df['Duration (days)'], errors='coerce')

    # 6. Analysis
    max_idx = df['Duration (days)'].idxmax()
    longest_trip = df.loc[max_idx]

    print("\n--- TOP 5 LONGEST MISSIONS ---")
    top_5 = df.nlargest(5, 'Duration (days)')
    print(top_5[['Date', 'Mission ID', 'Destination', 'Duration (days)']])

    print("\n--- STATISTICS ---")
    print(df['Duration (days)'].describe())

    return longest_trip

# --- Execution ---
try:
    result = get_longest_mission('space_missions.log')
    
    print("-" * 30)
    print("🚀 LONGEST MISSION IDENTIFIED")
    print("-" * 30)
    print(result)
    
except FileNotFoundError:
    print("Error: 'space_missions.log' not found.")
except Exception as e:
    print(f"An error occurred: {e}")
