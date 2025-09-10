CAE Report Dashboard (Python Visualization)

This project is part of a portfolio demonstrating capabilities for the Senior CAE Integration Software Engineer role at NVIDIA.

## Goal

The primary goal of this project is to support and enhance CAE workflows by providing a robust reporting and visualization pipeline that operates independently of Omniverse. It demonstrates the ability to build practical, valuable tools for engineers, customers, and ISVs using standard Python libraries, showcasing how NVIDIA's ecosystem can integrate with existing engineering processes.

## Description

This repository contains a Python-based application that consumes CAE simulation results from a CSV file and presents them in two distinct ways:

1.  **Static PNG Report**: A script generates a single, consolidated image file with plots for key metrics (e.g., Stress vs. Step), suitable for automated reporting and formal documentation.
2.  **Interactive Web Dashboard**: A lightweight web application, built with Plotly Dash, allows for interactive exploration of the data, including zooming, panning, and hovering to inspect specific data points.

### Integration with NVIDIA Omniverse

While this project is a standalone tool, the CSV data it consumes is designed to be portable. The same dataset can be fed into an NVIDIA Omniverse extension to drive a high-fidelity, 3D visualization of the CAE results directly on a digital twin. This showcases a powerful hybrid workflow: initial analysis and reporting in this 2D dashboard, followed by in-depth, collaborative review in a 3D environment.

<img width="1866" height="957" alt="Screenshot 2025-09-10 013500" src="https://github.com/user-attachments/assets/4b807f28-e491-4c15-8720-04f3e707bf18" />

---

## Technology Stack

* **Language:** Python 3
* **Data Manipulation:** Pandas
* **Static Visualization:** Matplotlib
* **Interactive Visualization:** Plotly Dash

---

## Setup and Usage

### 1. Environment Setup

First, clone the repository and set up a Python virtual environment.

```bash
# Navigate to the project directory
cd cae-report-dashboard

# Create a virtual environment
python -m venv venv

# Activate the environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate
```

### 2. Install Dependencies

Install the required Python libraries using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 3. Usage

The project has two main scripts:

**A) To Generate the Static Report:**

Run the `cae_visualizer.py` script. The output image will be saved in the `plots/` directory.

```bash
python cae_visualizer.py
```

**B) To Launch the Interactive Dashboard:**

Run the `app.py` script from the `dashboard/` directory.

```bash
python dashboard/app.py
```

Navigate to the URL provided in the terminal (usually `http://127.0.0.1:8050/`) to view and interact with the dashboard.

---

## Skills Demonstrated for Senior CAE Integration Role

This project directly showcases key qualifications for the role:

* **Python Data Engineering and Visualization**: Proficiency in using core Python libraries (`pandas`, `matplotlib`, `plotly`) to process, analyze, and present complex engineering data in a clear and actionable format.
* **CAE Workflow Integration and Reporting**: Demonstrates a practical understanding of CAE workflows by creating tools that automate reporting and enhance data analysis, directly addressing the needs of simulation engineers.
* **Support for ISV/Customer Integration**: By building a standalone tool, this project proves the ability to develop solutions that integrate with existing customer and ISV workflows, even those that do not yet use Omniverse, showing a flexible and customer-centric approach to integration.
