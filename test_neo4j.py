from dotenv import load_dotenv
load_dotenv()

import os
from neo4j import GraphDatabase

uri = os.getenv("NEO4J_URI")
user = os.getenv("NEO4J_USERNAME")
password = os.getenv("NEO4J_PASSWORD")
database = os.getenv("NEO4J_DATABASE", "neo4j")

print("URI:", uri)
print("USER:", user)
print("DATABASE:", database)

driver = GraphDatabase.driver(uri, auth=(user, password))

with driver.session(database=database) as session:
    session.run("""
        CREATE (t:TestNode {name: 'Neo4j connection working'})
    """)

print("Test node created successfully")
