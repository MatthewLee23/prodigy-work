#!/bin/bash

# A script to run prodigy on all .pdb files in a folder,
# skipping any files that cause an error.

# --- Configuration ---
# The file where successful results will be saved.
OUTPUT_FILE="prodigy_results_all.txt"
# The file where error messages for failed files will be logged.
ERROR_LOG="prodigy_error_log.txt"
# Get the total number of PDB files to process for progress tracking.
TOTAL_FILES=$(ls -1 *.pdb | wc -l)
CURRENT_FILE=0

# --- Script Start ---
echo "Starting PRODIGY batch processing..."
# Clear previous results and logs at the start of a new run.
> "$OUTPUT_FILE"
> "$ERROR_LOG"

# Loop through every file ending with .pdb in the current directory.
for pdb_file in *.pdb; do
  # Increment the file counter
  ((CURRENT_FILE++))
  
  echo "--> Processing file ($CURRENT_FILE/$TOTAL_FILES): $pdb_file"

  # Run the prodigy command.
  # If the command succeeds (returns exit code 0), its output is appended to the results file.
  # If it fails, its error message (stderr) is appended to the error log.
  if prodigy "$pdb_file" >> "$OUTPUT_FILE" 2>> "$ERROR_LOG"; then
    # This block runs if the command was successful.
    echo "    ✅ Success: $pdb_file"
  else
    # This block runs if the command failed.
    echo "    ⚠️ Error: Failed to process $pdb_file. Check $ERROR_LOG for details. Skipping."
  fi
done

echo "🚀 Batch processing complete!"
echo "Successful results are in: $OUTPUT_FILE"
echo "Errors are logged in: $ERROR_LOG"