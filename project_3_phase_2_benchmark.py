import argparse, time, csv, random, math

from enum import Enum 
from pathlib import Path 
from typing import Callable
import numpy as np
import sys

# import requirements
from graph import Graph # type: ignore
from graph_algorithms import get_diameter # type: ignore
from graph_algorithms import get_clustering_coefficient # type: ignore
from graph_algorithms import get_degree_distribution # type: ignore

DATA_DIRECTORY = Path('proj_3_phase_2_data')

FIRST_TWO_ALGORITHMS: dict[str, Callable[[list[int]], None]] = {
    'get_diameter': get_diameter,
    'get_clustering_coefficient': get_clustering_coefficient,
}

def generate_erdos_renyi(n): # n == number of vertices
    p = (2.0 * math.log(n)) / float(n)
    edges_set = set()
    v = 1
    w = -1
    while (v < n):
        r = random.random()
        w = w + 1 + math.floor(math.log(1 - r) / math.log(1 - p))
        while w >= v and v < n:
            w = w - v
            v += 1
        if v < n:
            edges_set.add((v, w))

    graph = Graph(n, edges_set)
    return graph

def get_data_path(algorithm_name: str) -> Path:
    directory = DATA_DIRECTORY / algorithm_name # data/bubble_sort
    directory.mkdir(parents=True, exist_ok=True)
    return directory / 'graph_data.csv' # data/bubble_sort/uniform.csv

def save_data(size: int, algorithm_name: str, data: int):
    path = get_data_path(algorithm_name)
    with path.open('a') as file:
        writer = csv.writer(file)
        writer.writerow([size, data])

def save_dictionary(algorithm_name: str, data: int):
    path = get_data_path(algorithm_name)
    with path.open('a') as file:
        writer = csv.writer(file)
        for k, v in data.items():
            writer.writerow([k, v])

def first_two_benchmarks(size, num_iterations):
    for _ in range(num_iterations):
        graph = generate_erdos_renyi(size)
        for algorithm_name, algorithm in FIRST_TWO_ALGORITHMS.items():
            data = algorithm(graph)
            save_data(size, algorithm_name, data)

def all_benchmarks():
    print('First two algorithms:', ', '.join(FIRST_TWO_ALGORITHMS.keys()))
    sizes = [100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]
    current_iterations = 0
    
    for size in sizes:
        if 100 <= size and size <= 10000:
            current_iterations = 10
        else:
            current_iterations = 5
        start_time_ns = time.time_ns()
        first_two_benchmarks(size, current_iterations)
        end_time_ns = time.time_ns()
        elapsed_time = end_time_ns - start_time_ns

        # Using `end_time_ns - start_time_ns` and dividing by 1e9 to convert ns -> s
        print(f'Size: {size},\tdone in {elapsed_time/1e9:.3f}s')

    print('Last algorithm: get_degree_distribution')
    last_sizes = [1000, 10000, 100000]
    for size in last_sizes:
        algo_name = ""
        if size == 1000:
            algo_name = "get_degree_distribution-1000"
        elif size == 10000:
            algo_name = "get_degree_distribution-10000"
        else:
            algo_name = "get_degree_distribution-100000"

        start_time_ns = time.time_ns()

        graph = generate_erdos_renyi(size)
        data = get_degree_distribution(graph)
        save_dictionary(algo_name, data)

        end_time_ns = time.time_ns()
        elapsed_time = end_time_ns - start_time_ns
        print(f'Size: {size},\tdone in {elapsed_time/1e9:.3f}s')

if __name__ == '__main__':
    all_benchmarks()