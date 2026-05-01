from dotenv import load_dotenv
load_dotenv()

import os
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
)

database = os.getenv("NEO4J_DATABASE", "neo4j")


def get_graph_context(document_id, limit=100):
    query = """
    MATCH (d:Document {id: $document_id})-[r]->(e)
    RETURN d.id AS document_id,
           d.document_type AS document_type,
           type(r) AS relationship,
           e.name AS entity_name,
           e.type AS entity_type
    LIMIT $limit
    """

    with driver.session(database=database) as session:
        result = session.run(
            query,
            document_id=document_id,
            limit=limit
        )

        rows = []
        for record in result:
            rows.append({
                "document_id": record["document_id"],
                "document_type": record["document_type"],
                "relationship": record["relationship"],
                "entity_name": record["entity_name"],
                "entity_type": record["entity_type"]
            })

    return rows
