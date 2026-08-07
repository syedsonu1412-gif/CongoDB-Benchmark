from cognodb.connect import CognoDBConnection


class CognoDBQueries:

    def __init__(self):
        self.db = CognoDBConnection()
        self.session = self.db.get_session()

    def one_hop(self, node_id):
        query = """
        MATCH (n:Node {id:$id})-[:LINKS_TO]->(m)
        RETURN count(m) AS result
        """
        return self.session.run(query, id=node_id).single()

    def two_hop(self, node_id):
        query = """
        MATCH (n:Node {id:$id})-[:LINKS_TO]->()-[:LINKS_TO]->(m)
        RETURN count(m) AS result
        """
        return self.session.run(query, id=node_id).single()

    def three_hop(self, node_id):
        query = """
        MATCH (n:Node {id:$id})-[:LINKS_TO]->()-[:LINKS_TO]->()-[:LINKS_TO]->(m)
        RETURN count(m) AS result
        """
        return self.session.run(query, id=node_id).single()

    def point_lookup(self, node_id):
        query = """
        MATCH (n:Node {id:$id})
        RETURN n
        """
        return self.session.run(query, id=node_id).single()

    def aggregation(self):
        query = """
        MATCH (n:Node)
        RETURN count(n) AS total_nodes
        """
        return self.session.run(query).single()

    def close(self):
        self.session.close()
        self.db.close()


if __name__ == "__main__":
    queries = CognoDBQueries()

    print(queries.one_hop("1"))
    print(queries.point_lookup("1"))
    print(queries.aggregation())

    queries.close()