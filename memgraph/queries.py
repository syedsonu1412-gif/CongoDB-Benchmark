import time
from connect import MemgraphConnection

db = MemgraphConnection().get_connection()


def one_hop(node):

    query = f"""
    MATCH (n:Node {{id:'{node}'}})-[:LINKS_TO]->(m)
    RETURN count(m) AS count
    """

    start = time.time()
    list(db.execute_and_fetch(query))
    return time.time() - start


def two_hop(node):

    query = f"""
    MATCH (n:Node {{id:'{node}'}})-[:LINKS_TO]->()-[:LINKS_TO]->(m)
    RETURN count(m) AS count
    """

    start = time.time()
    list(db.execute_and_fetch(query))
    return time.time() - start


def three_hop(node):

    query = f"""
    MATCH (n:Node {{id:'{node}'}})-[:LINKS_TO]->()-[:LINKS_TO]->()-[:LINKS_TO]->(m)
    RETURN count(m) AS count
    """

    start = time.time()
    list(db.execute_and_fetch(query))
    return time.time() - start


def point_lookup(node):

    query = f"""
    MATCH (n:Node {{id:'{node}'}})
    RETURN n
    """

    start = time.time()
    list(db.execute_and_fetch(query))
    return time.time() - start


def aggregation():

    query = """
    MATCH (n:Node)
    RETURN count(n) AS total
    """

    start = time.time()
    list(db.execute_and_fetch(query))
    return time.time() - start


if __name__ == "__main__":

    print("====================================")
    print("Running Memgraph Benchmarks")
    print("====================================")

    print("1 Hop        :", one_hop("1"))
    print("2 Hop        :", two_hop("1"))
    print("3 Hop        :", three_hop("1"))
    print("Point Lookup :", point_lookup("1"))
    print("Aggregation  :", aggregation())