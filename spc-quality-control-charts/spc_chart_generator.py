"""
SPC Chart Generator

This script reads sample quality process data from a CSV file and generates:
1. X-bar and R chart for variable measurement data
2. P chart for attribute defect proportion data

Input:
spc_sample_data.csv

Outputs:
xbar_r_chart.png
p_chart.png
"""

import pandas as pd
import matplotlib.pyplot as plt


INPUT_FILE = "spc_sample_data.csv"


def load_data(file_path):
    """
    Loads the SPC sample data and performs basic validation.
    """
    try:
        data = pd.read_csv(file_path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Input file not found: {file_path}")

    required_columns = [
        "sample_id",
        "measurement_1",
        "measurement_2",
        "measurement_3",
        "measurement_4",
        "measurement_5",
        "units_inspected",
        "defective_units"
    ]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")

    numeric_columns = required_columns

    for column in numeric_columns:
        if not pd.api.types.is_numeric_dtype(data[column]):
            raise ValueError(f"Column must contain numeric values: {column}")

    if (data["units_inspected"] <= 0).any():
        raise ValueError("units_inspected must be greater than zero")

    if (data["defective_units"] < 0).any():
        raise ValueError("defective_units cannot be negative")

    if (data["defective_units"] > data["units_inspected"]).any():
        raise ValueError("defective_units cannot be greater than units_inspected")

    return data


def calculate_xbar_r_values(data):
    """
    Calculates sample averages and ranges for X-bar and R chart.
    """
    measurement_columns = [
        "measurement_1",
        "measurement_2",
        "measurement_3",
        "measurement_4",
        "measurement_5"
    ]

    data["sample_mean"] = data[measurement_columns].mean(axis=1)
    data["sample_range"] = data[measurement_columns].max(axis=1) - data[measurement_columns].min(axis=1)

    xbar_bar = data["sample_mean"].mean()
    r_bar = data["sample_range"].mean()

    # SPC constants for subgroup size n = 5
    A2 = 0.577
    D3 = 0
    D4 = 2.114

    xbar_ucl = xbar_bar + A2 * r_bar
    xbar_lcl = xbar_bar - A2 * r_bar

    r_ucl = D4 * r_bar
    r_lcl = D3 * r_bar

    return {
        "xbar_bar": xbar_bar,
        "r_bar": r_bar,
        "xbar_ucl": xbar_ucl,
        "xbar_lcl": xbar_lcl,
        "r_ucl": r_ucl,
        "r_lcl": r_lcl
    }


def generate_xbar_r_chart(data, limits):
    """
    Generates X-bar and R chart as one PNG image.
    """
    sample_ids = data["sample_id"]

    fig, axes = plt.subplots(2, 1, figsize=(12, 9))

    # X-bar chart
    axes[0].plot(sample_ids, data["sample_mean"], marker="o")
    axes[0].axhline(limits["xbar_bar"], linestyle="--", label="Center Line")
    axes[0].axhline(limits["xbar_ucl"], linestyle="--", label="UCL")
    axes[0].axhline(limits["xbar_lcl"], linestyle="--", label="LCL")
    axes[0].set_title("X-bar Chart")
    axes[0].set_xlabel("Sample ID")
    axes[0].set_ylabel("Sample Mean")
    axes[0].legend()

    # R chart
    axes[1].plot(sample_ids, data["sample_range"], marker="o")
    axes[1].axhline(limits["r_bar"], linestyle="--", label="Center Line")
    axes[1].axhline(limits["r_ucl"], linestyle="--", label="UCL")
    axes[1].axhline(limits["r_lcl"], linestyle="--", label="LCL")
    axes[1].set_title("R Chart")
    axes[1].set_xlabel("Sample ID")
    axes[1].set_ylabel("Sample Range")
    axes[1].legend()

    plt.tight_layout()
    plt.savefig("xbar_r_chart.png")
    plt.close()


def calculate_p_chart_values(data):
    """
    Calculates P chart values and control limits.
    """
    data["defect_proportion"] = data["defective_units"] / data["units_inspected"]

    total_defective = data["defective_units"].sum()
    total_inspected = data["units_inspected"].sum()

    p_bar = total_defective / total_inspected

    # Since sample size is constant here, use the common sample size
    n = data["units_inspected"].iloc[0]

    sigma_p = ((p_bar * (1 - p_bar)) / n) ** 0.5
    p_ucl = p_bar + 3 * sigma_p
    p_lcl = max(0, p_bar - 3 * sigma_p)

    return {
        "p_bar": p_bar,
        "p_ucl": p_ucl,
        "p_lcl": p_lcl
    }


def generate_p_chart(data, limits):
    """
    Generates P chart as a PNG image.
    """
    sample_ids = data["sample_id"]

    plt.figure(figsize=(12, 6))
    plt.plot(sample_ids, data["defect_proportion"], marker="o")
    plt.axhline(limits["p_bar"], linestyle="--", label="Center Line")
    plt.axhline(limits["p_ucl"], linestyle="--", label="UCL")
    plt.axhline(limits["p_lcl"], linestyle="--", label="LCL")
    plt.title("P Chart - Defective Unit Proportion")
    plt.xlabel("Sample ID")
    plt.ylabel("Defect Proportion")
    plt.legend()
    plt.tight_layout()
    plt.savefig("p_chart.png")
    plt.close()


def main():
    """
    Main execution function.
    """
    try:
        data = load_data(INPUT_FILE)

        xbar_r_limits = calculate_xbar_r_values(data)
        generate_xbar_r_chart(data, xbar_r_limits)

        p_chart_limits = calculate_p_chart_values(data)
        generate_p_chart(data, p_chart_limits)

        print("SPC charts generated successfully.")
        print("Output files:")
        print("- xbar_r_chart.png")
        print("- p_chart.png")

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()