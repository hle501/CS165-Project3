import csv, os

from collections import defaultdict
from functools import cache

from matplotlib import pyplot as plt  
import numpy as np 
from project_3_phase_2_benchmark import get_data_path

def load_data(algorithm_name: str) -> dict[int, list[float]]:
    path = get_data_path(algorithm_name)
    data = defaultdict[int, list[float]](list) # key= input size, value: time in ns

    with path.open() as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if not row or not row[0].isdigit():
                continue
            data[int(row[0])].append(float(row[1]))

    return data


@cache # compute average time for each input
def load_avg_data(algorithm_name: str) -> tuple[list[int], list[float]]:
    data = load_data(algorithm_name)
    sorted_sizes = sorted(data.keys())
    avg_data = [sum(data[size]) / len(data[size]) for size in sorted_sizes]
    return sorted_sizes, avg_data

def add_to_plot(algorithm_name: str):
    n, T_n = load_avg_data(algorithm_name)
    plt.plot(n, T_n, marker='o') # plot points
    if (algorithm_name == 'get_diameter'):
        m, b = np.polyfit(np.log10(n), T_n, 1)
        trendline = m * np.log10(n) + b
        plt.plot(n, trendline, linestyle='--', color='red', label=f'Log Fit: {m:.2f} log10(n) + {b:.2f}')
    plt.xscale('log')

def plot_degree_distribution(algorithm_name, n):
    # 1. Read (degree, count) pairs from CSV
    path = get_data_path(algorithm_name)
    data = []
    with path.open() as f:
        reader = csv.reader(f)
        for row in reader:
            if row:  # skip blank lines
                deg, count = int(row[0]), int(row[1])
                if deg > 0 and count > 0:  # safe for log-log
                    data.append((deg, count))

    # 2. Sort ascending by degree so lines connect in order
    data.sort(key=lambda x: x[0])
    degrees = [x[0] for x in data]
    counts = [x[1] for x in data]

    # --- Plot 1: Lin-Lin Scale ---
    plt.figure(figsize=(8, 5))
    plt.plot(degrees, counts, marker='o', linestyle='-', markersize=4)
    plt.xlabel('Degree (d)')
    plt.ylabel('Number of Vertices')
    plt.title(f'Degree Distribution (n = {n:,}) - Lin-Lin Scale')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(f'degree_dist_{n}_linlin.png', dpi=150)
    plt.close()

    # --- Plot 2: Log-Log Scale ---
    plt.figure(figsize=(8, 5))
    plt.scatter(degrees, counts, s=25)  # scatter is cleanest for log-log
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Degree (d) [log scale]')
    plt.ylabel('Number of Vertices [log scale]')
    plt.title(f'Degree Distribution (n = {n:,}) - Log-Log Scale')
    plt.grid(True, which='both', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(f'degree_dist_{n}_loglog.png', dpi=150)
    plt.close()

if __name__ == '__main__':
    plt.figure(num=1, figsize=(8, 5), dpi=150, facecolor='w', edgecolor='k')
    output_dir = "proj_3_phase_2_plots"
    os.makedirs(output_dir, exist_ok=True)

    algo_dict = {'get_diameter': 'Diameter', 'get_clustering_coefficient': 'Clustering Coefficient'}

    for algo, title in algo_dict.items():
        print(f"{title}:")
        add_to_plot(algo)
        
        plt.title(f"{title} - Lin-Log Scale")
        plt.xlabel("Number of Vertices (n)")
        plt.ylabel(title)

        if (algo == 'get_diameter'):
            plt.legend()
        plt.tight_layout()
        save_path = os.path.join(output_dir, f"{algo}.png")
        plt.savefig(save_path)
        plt.clf()
        print()

    # plot_degree_distribution('get_degree_distribution-1000', 1000)
    # plot_degree_distribution('get_degree_distribution-10000', 10000)
    # plot_degree_distribution('get_degree_distribution-100000', 100000)
    print("Done")