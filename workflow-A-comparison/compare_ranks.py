import pandas as pd
import re

# --- Step 1: Parse and Rank the PRODIGY TXT file ---
print("Parsing PRODIGY results...")

# Define regular expressions to find the PDB ID and the Kd value
pdb_regex = re.compile(r'\[\+\] Parsed structure file (\w+)')
kd_regex = re.compile(r'\[\+\+\] Predicted dissociation constant \(M\) at 25\.0˚C:\s+([\d.eE+-]+)')

prodigy_data = []
current_pdb = None

# Read the text file line by line
try:
    with open('prodigy_results_all.txt', 'r') as f:
        for line in f:
            pdb_match = pdb_regex.search(line)
            if pdb_match:
                current_pdb = pdb_match.group(1)

            kd_match = kd_regex.search(line)
            if kd_match and current_pdb:
                kd_value = float(kd_match.group(1))
                prodigy_data.append({'PDB': current_pdb.upper(), 'Predicted_KD': kd_value})
                current_pdb = None
except FileNotFoundError:
    print("Error: 'prodigy_results_all.txt' not found. Make sure it's in the same directory.")
    exit()

# Create a DataFrame and sort it by the predicted Kd value
prodigy_df = pd.DataFrame(prodigy_data)
prodigy_df_sorted = prodigy_df.sort_values(by='Predicted_KD').reset_index(drop=True)
prodigy_df_sorted['Predicted_Rank'] = prodigy_df_sorted.index + 1
print(f"Found and ranked {len(prodigy_df_sorted)} entries from PRODIGY file.")


# --- Step 2: Read and Rank the Experimental Excel File ---
print("\nParsing experimental data...")

try:
    # MODIFIED LINE: Use read_excel for .xlsx files
    experimental_df = pd.read_excel('PPB-Affinity.xlsx')
except FileNotFoundError:
    print("Error: 'PPB-Affinity.xlsx' not found. Make sure it's in the same directory.")
    exit()

# Ensure the PDB IDs are uppercase for consistent merging
experimental_df['PDB'] = experimental_df['PDB'].str.upper()

# Sort by the experimental Kd value
experimental_df_sorted = experimental_df.sort_values(by='KD(M)').reset_index(drop=True)
experimental_df_sorted['Experimental_Rank'] = experimental_df_sorted.index + 1
print(f"Found and ranked {len(experimental_df_sorted)} entries from Excel file.")


# --- Step 3: Merge and Compare ---
print("\nMerging and creating comparison table...")

comparison_df = pd.merge(
    prodigy_df_sorted[['PDB', 'Predicted_KD', 'Predicted_Rank']],
    experimental_df_sorted[['PDB', 'KD(M)', 'Experimental_Rank']],
    on='PDB',
    how='inner'
)

# --- Final Output ---
print("\n--- Comparison of Predicted vs. Experimental Rankings ---")
pd.set_option('display.max_rows', None)
print(comparison_df)