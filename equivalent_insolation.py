from typing import Literal

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.axes import Axes
from matplotlib.ticker import ScalarFormatter
from pandas import DataFrame

L_SUN = 3.828e26 #Lsun in Watts
AU_METERS = 1.495978707e11 # 1 AU in meters

def main():
    filename = "exo_filter_star_alldata-result.csv"
    df = load_data(filename)

    compute_sma(df)
    compute_flux(df)
    compute_insolation_adjusted_sma(df)
    plot_equivalent_distance(df, "both")

def plot_equivalent_distance(exo_data: DataFrame, mode: Literal["linear", "log", "both"]):
    match mode:
        case "log":
            _fig, ax = plt.subplots(figsize=(10,6))
            plot_equivalent_distance_log(exo_data, ax)
            plt.show()
        case "linear":
            _fig, ax = plt.subplots(figsize=(10,6))
            plot_equivalent_distance_linear(exo_data, ax)
            plt.show()
        case "both":
            _fig, (ax_log, ax_lin) = plt.subplots(1, 2, figsize=(18,6))
            plot_equivalent_distance_linear(exo_data, ax_lin)
            plot_equivalent_distance_log(exo_data, ax_log)
            plt.tight_layout()
            plt.show()


def plot_equivalent_distance_log(exo_data: DataFrame, ax: Axes, n_bins: int = 40, color: str = "teal"):
    eq_sma = exo_data['equivalent_insolation_sma_au']
    bins = np.logspace(np.log10(eq_sma.min()), np.log10(eq_sma.max()), n_bins)

    sns.histplot(eq_sma, bins=bins, kde=False, color=color, ax=ax)
    ax.set_title('Distribution of Candidate Planets by Equivalent Solar-Orbit Distance')
    ax.set_xlabel(r'Equivalent Distance $a_{\mathrm{eq}} = a * \sqrt{L/L_{\odot}}$ (AU)')
    ax.set_ylabel('Number of Planet Candidates')

    ax.set_xscale('log')
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.ticklabel_format(style="plain", axis="x")

    ax.grid(True, linestyle='--', alpha=0.5, which="both")

def plot_equivalent_distance_linear(exo_data: DataFrame, ax: Axes, n_bins: int = 40, color: str = "orange"):
    eq_sma = exo_data['equivalent_insolation_sma_au']
    max_range = np.percentile(eq_sma, 99)
    bins = np.linspace(eq_sma.min(), max_range, n_bins)

    sns.histplot(eq_sma, bins=bins, kde=False, color=color, ax=ax)
    ax.set_title('Distribution of Candidate Planets by Equivalent Solar-Orbit Distance (Through 99th Percentile)')
    ax.set_xlabel(r'Equivalent Distance $a_{\mathrm{eq}} = a * \sqrt{L/L_{\odot}}$ (AU)')
    ax.set_ylabel('Number of Planet Candidates')

    ax.grid(True, linestyle='--', alpha=0.5, which="both")

def compute_sma(exo_data: DataFrame) -> None:
    # make period use years
    exo_data['period_years'] = exo_data['period'] / 365.25
    
    # calculate SMA using kepler's 3rd law: a^3 = M_star * P^2, in AU and meters
    exo_data['calculated_sma_au'] = (exo_data['m1'] * (exo_data['period_years'] ** 2)) ** (1.0 / 3.0)
    exo_data['calculated_sma_m'] = exo_data['calculated_sma_au'] * AU_METERS

def compute_insolation_adjusted_sma(exo_data: DataFrame):
    exo_data['equivalent_insolation_sma_au'] = exo_data['calculated_sma_au'] * np.sqrt(exo_data['lum_flame'])
    exo_data['equivalent_insolation_sma_au'] = exo_data['equivalent_insolation_sma_au'].dropna()
    exo_data.query('equivalent_insolation_sma_au >= 0.0', inplace=True)

def compute_flux(exo_data: DataFrame) -> None:
    # Flux = L_star / (4pi*d^2), where L_star is in W and d is in meters
    exo_data['stellar_flux_absolute_w_m2'] = (exo_data['lum_flame'] * L_SUN) / (4.0 * np.pi * (exo_data['calculated_sma_m'] ** 2.0))
    exo_data['stellar_flux_relative'] = exo_data['stellar_flux_absolute_w_m2'] / 1361.0

def load_data(exo_file: str) -> DataFrame:
    exo_raw = pd.read_csv(filepath_or_buffer=exo_file)
    print("Columns:", exo_raw.columns.tolist())
    return exo_raw.copy()

def display(exo_data: DataFrame, cols: list[str], n: int = 10) -> None:
    print(exo_data[cols].head(n))


if __name__ == "__main__":
    main()
