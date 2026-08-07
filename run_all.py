import subprocess
import sys

commands = [
    ("CognoDB Connection", "python cognodb/connect.py"),
    ("CognoDB Load", "python cognodb/load.py"),
    ("CognoDB Benchmark", "python cognodb/benchmark.py"),

    ("Neo4j Connection", "python neo4j/connect.py"),
    ("Neo4j Load", "python neo4j/load.py"),
    ("Neo4j Benchmark", "python neo4j/benchmark.py"),

    ("Memgraph Connection", "python memgraph/connect.py"),
    ("Memgraph Load", "python memgraph/load.py"),
    ("Memgraph Benchmark", "python memgraph/benchmark.py"),

    ("ArangoDB Connection", "python arangodb/connect.py"),
    ("ArangoDB Load", "python arangodb/load.py"),
    ("ArangoDB Benchmark", "python arangodb/benchmark.py"),

    ("Generate Charts", "python generate_charts.py"),
]

print("=" * 60)
print("GRAPH DATABASE CLOUD BENCHMARK")
print("=" * 60)

for title, cmd in commands:
    print(f"\n{'='*20} {title} {'='*20}")

    result = subprocess.run(cmd, shell=True)

    if result.returncode != 0:
        print(f"\n❌ {title} failed.")
        sys.exit(1)

print("\n" + "=" * 60)
print("🎉 ALL BENCHMARKS COMPLETED SUCCESSFULLY!")
print("=" * 60)