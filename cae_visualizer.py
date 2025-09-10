# --- Step 1: Import our "tools" (the libraries we installed) ---
# We need pandas to read the CSV, matplotlib.pyplot to draw the plots, and os to handle file paths.
import pandas as pd
import matplotlib.pyplot as plt
import os

# --- Step 2: Define where our files are ---
# This makes our code cleaner and easier to change later.
# It tells the script to look for a 'data' folder and a 'plots' folder.
DATA_DIR = 'data'
PLOTS_DIR = 'plots'
CSV_FILE_PATH = os.path.join(DATA_DIR, 'simulation_results.csv')
PLOT_FILE_PATH = os.path.join(PLOTS_DIR, 'cae_static_report.png')

# --- Step 3: Define the main function that does the work ---
def create_static_plot():
    """Reads CAE data from the CSV and generates a consolidated static plot."""
    print("Generating static report plot...")

    # First, make sure the 'plots' directory exists. If not, create it.
    if not os.path.exists(PLOTS_DIR):
        os.makedirs(PLOTS_DIR)

    # Use a 'try...except' block for error handling.
    # This tries to read the file, but if it's not found, it prints a helpful message instead of crashing.
    try:
        # Use pandas to read our CSV into a "DataFrame" - think of it as a smart spreadsheet in Python.
        df = pd.read_csv(CSV_FILE_PATH)
    except FileNotFoundError:
        print(f"Error: '{CSV_FILE_PATH}' not found. Make sure the file exists in the 'data' folder.")
        return # Exit the function if the file isn't found.

    # Create our canvas. `plt.subplots(2, 1)` means we want a figure with 2 rows and 1 column of plots.
    # `fig` is the entire image file, and `ax1`, `ax2` are the individual plots (axes).
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # Add a main title for the whole image.
    fig.suptitle('CAE Simulation Static Report', fontsize=16)

    # --- Draw the first plot on `ax1` ---
    # We tell it to plot the 'step' column on the x-axis and the 'stress' column on the y-axis.
    ax1.plot(df['step'], df['stress_xx (MPa)'], marker='.', color='b')
    ax1.set_title('Stress vs. Simulation Step') # Add a title to this specific plot
    ax1.set_xlabel('Simulation Step')         # Label the x-axis
    ax1.set_ylabel('Stress XX (MPa)')         # Label the y-axis
    ax1.grid(True)                            # Add a grid for readability

    # --- Draw the second plot on `ax2` ---
    ax2.plot(df['step'], df['displacement_z (mm)'], marker='.', color='r')
    ax2.set_title('Displacement vs. Simulation Step')
    ax2.set_xlabel('Simulation Step')
    ax2.set_ylabel('Displacement Z (mm)')
    ax2.grid(True)

    # This automatically adjusts spacing to prevent labels from overlapping.
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    
    # Finally, save the entire figure to the path we defined earlier.
    plt.savefig(PLOT_FILE_PATH)
    plt.close() # Close the plot to free up memory.

    print(f"Static report generated and saved as '{PLOT_FILE_PATH}'")

# --- Step 4: Make the script runnable ---
# This standard Python line means "if someone runs this file directly,
# then execute the create_static_plot function."
if __name__ == '__main__':
    create_static_plot()
