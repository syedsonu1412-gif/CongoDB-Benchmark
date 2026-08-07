# Graph Database Cloud Benchmarking

## Overview

This project benchmarks four graph database platforms using the same dataset, benchmark methodology, and Python-based automation.

The objective is to provide a fair, reproducible comparison of graph database performance across common graph operations such as node lookup, traversal, and aggregation.

---

## Databases Compared

- CognoDB Cloud
- Neo4j
- Memgraph
- ArangoDB

---

## Dataset

**Dataset Name:** Wiki-Vote Dataset

**Source:** SNAP (Stanford Network Analysis Project)

Dataset Statistics:

- Nodes: Approximately 7,100
- Relationships: 103,689

The identical dataset was loaded into every database platform.

---

## Benchmark Methodology

### Warm-up

- 10 warm-up executions before recording benchmark results.

### Benchmark Iterations

- 100 executions per query.

### Metrics Collected

For every benchmark workload, the following statistics were recorded:

- Average Latency (ms)
- Minimum Latency (ms)
- Maximum Latency (ms)
- P50 Latency
- P95 Latency

---

## Benchmark Queries

The following workloads were executed on every database:

- Count Nodes
- Point Lookup
- 1-Hop Traversal
- 2-Hop Traversal
- 3-Hop Traversal
- Aggregation

---

## Project Structure

```text
CongoDB-Benchmark/
│
├── arangodb/
│   ├── connect.py
│   ├── load.py
│   └── benchmark.py
│
├── cognodb/
│   ├── connect.py
│   ├── load.py
│   └── benchmark.py
│
├── neo4j/
│   ├── connect.py
│   ├── load.py
│   └── benchmark.py
│
├── memgraph/
│   ├── connect.py
│   ├── load.py
│   └── benchmark.py
│
├── datasets/
│
├── results/
│   ├── cognodb_results.csv
│   ├── neo4j_results.csv
│   ├── memgraph_results.csv
│   ├── arangodb_results.csv
│   └── comparison.csv
│
├── charts/
│
├── generate_charts.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Environment

**Operating System**

- Windows 11

**Programming Language**

- Python 3.14

### Python Libraries

- neo4j
- python-arango
- gqlalchemy
- python-dotenv
- pandas
- matplotlib

---

## Installation

Clone the repository.

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file and configure your database credentials.

Example:

```text
COGNODB_URI=
COGNODB_USERNAME=
COGNODB_PASSWORD=

NEO4J_URI=
NEO4J_USERNAME=
NEO4J_PASSWORD=

MEMGRAPH_HOST=
MEMGRAPH_PORT=
MEMGRAPH_USERNAME=
MEMGRAPH_PASSWORD=

ARANGO_HOST=
ARANGO_USERNAME=
ARANGO_PASSWORD=
ARANGO_DATABASE=
```

Never commit real credentials to GitHub.

---

## Loading the Dataset

Run the loader for each database:

```bash
python cognodb/load.py
python neo4j/load.py
python memgraph/load.py
python arangodb/load.py
```

---

## Running Benchmarks

Execute:

```bash
python cognodb/benchmark.py

python neo4j/benchmark.py

python memgraph/benchmark.py

python arangodb/benchmark.py
```

---

## Generating Charts

Generate comparison charts:

```bash
python generate_charts.py
```

Generated images will be saved inside the `charts/` folder.

---

## Results

Benchmark results are available in:

- `results/cognodb_results.csv`
- `results/neo4j_results.csv`
- `results/memgraph_results.csv`
- `results/arangodb_results.csv`
- `results/comparison.csv`

Generated visualizations are stored in the `charts/` directory.

---

## Observations

- Neo4j produced the lowest latency for most of the tested workloads in this benchmark.
- CognoDB delivered stable performance on its free-tier cloud instance.
- ArangoDB completed traversal and aggregation workloads successfully after configuring the graph correctly.
- Memgraph successfully executed all benchmark workloads, though with higher observed latency in this environment.
- Measured performance may be affected by network conditions and free-tier resource limits.

---

## Limitations

- Benchmarks were executed on free-tier cloud resources.
- Network latency can influence measured response times.
- Resource allocations are not identical across all providers.
- Results represent this specific test environment and dataset.

---

## Future Improvements

- Benchmark concurrent read/write workloads.
- Measure data loading throughput for every platform.
- Record CPU, memory, and storage utilization.
- Test larger graph datasets.

---

## Author

**SONU SYED**

Graph Database Cloud Benchmarking Assignment