import time
from connect import Neo4jConnection

db = Neo4jConnection()
session = db.get_session()


def one_hop(node):

    query = """
    MATCH (n:Node {id:$id})-[:LINKS_TO]->(m)
    RETURN count(m)
    """

    start = time.time()
    session.run(query, id=node).single()
    return time.time() - start


def two_hop(node):

    query = """
    MATCH (n:Node {id:$id})-[:LINKS_TO]->()-[:LINKS_TO]->(m)
    RETURN count(m)
    """

    start = time.time()
    session.run(query, id=node).single()
    return time.time() - start


def three_hop(node):

    query = """
    MATCH (n:Node {id:$id})-[:LINKS_TO]->()-[:LINKS_TO]->()-[:LINKS_TO]->(m)
    RETURN count(m)
    """

    start = time.time()
    session.run(query, id=node).single()
    return time.time() - start


def point_lookup(node):

    query = """
    MATCH (n:Node {id:$id})
    RETURN n
    """

    start = time.time()
    session.run(query, id=node).single()
    return time.time() - start


def aggregation():

    query = """
    MATCH (n:Node)
    RETURN count(n)
    """

    start = time.time()
    session.run(query).single()
    return time.time() - start


if __name__ == "__main__":

    print("1 Hop :", one_hop("1"))
    print("2 Hop :", two_hop("1"))
    print("3 Hop :", three_hop("1"))
    print("Lookup :", point_lookup("1"))
    print("Aggregation :", aggregation())

    session.close()
    db.close()