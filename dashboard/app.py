# --- Step 1: Import our web and plotting tools ---
# Dash is the framework for building the website itself.
# Plotly Express (px) is used to create the interactive figures.
import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd
import os

# --- Step 2: Define the path to our data file ---
# This is tricky! Because this script is in the 'dashboard' subfolder, we need to tell it
# to go 'up' one level to find the 'data' folder. `os.path.join` handles this correctly for any OS.
CSV_FILE_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'simulation_results.csv')

# --- Step 3: Load the data with pandas ---
try:
    df = pd.read_csv(CSV_FILE_PATH)
except FileNotFoundError:
    # If the data file is missing, create an empty DataFrame. This prevents the app from crashing.
    df = pd.DataFrame({
        'step': [],
        'stress_xx (MPa)': [],
        'displacement_z (mm)': []
    })
    print(f"Warning: Data file not found at '{CSV_FILE_PATH}'. Dashboard will be empty.")


# --- Step 4: Initialize the Dash application ---
# This line creates the web server application.
app = dash.Dash(__name__)

# --- Step 5: Define the layout of the webpage ---
# This section is like writing HTML, but using Python.
# It describes what components will be on the page and in what order.
app.layout = html.Div(children=[
    # `html.H1` creates a top-level header.
    html.H1(
        children='Interactive CAE Report Dashboard',
        style={'textAlign': 'center'} # We can add CSS styling here.
    ),

    # `html.Div` is a container, here used for a subtitle.
    html.Div(children='Hover over data points to see values, or click and drag to zoom.', style={'textAlign': 'center'}),

    # `dcc.Graph` is a special Dash component that renders our interactive Plotly charts.
    dcc.Graph(
        id='stress-graph',
        # The `figure` is created by Plotly Express. This one line creates the entire interactive chart.
        figure=px.line(df, x='step', y='stress_xx (MPa)',
                       title='Interactive Stress vs. Simulation Step', markers=True)
    ),

    dcc.Graph(
        id='displacement-graph',
        figure=px.line(df, x='step', y='displacement_z (mm)',
                       title='Interactive Displacement vs. Simulation Step', markers=True,
                       color_discrete_sequence=['red']) # We can customize colors here.
    )
])

# --- Step 6: Make the web server runnable ---
if __name__ == '__main__':
    # This command starts the web server. `debug=True` is helpful during development
    # because it automatically reloads the server when you save a change to the file.
    app.run(debug=True)

