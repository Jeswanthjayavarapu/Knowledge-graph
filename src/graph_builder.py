from dotenv import load_dotenv
load_dotenv()

import os
from datetime import datetime
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
)

database = os.getenv("NEO4J_DATABASE", "neo4j")


def save_document_graph(ocr_text, extracted_data):
    document_id = f"doc_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    with driver.session(database=database) as session:
        session.run(
            """
            MERGE (d:Document {id: $document_id})
            SET d.document_type = $document_type,
                d.ocr_text = $ocr_text,
                d.created_at = datetime()
            """,
            document_id=document_id,
            document_type=extracted_data.get("document_type", "image_document"),
            ocr_text=ocr_text
        )

        fields = ["vendor", "date", "invoice_number", "tax", "total"]

        for field in fields:
            value = extracted_data.get(field)

            if value:
                session.run(
                    """
                    MATCH (d:Document {id: $document_id})
                    MERGE (e:Entity {name: $value, type: $field})
                    MERGE (d)-[:HAS_ENTITY]->(e)
                    """,
                    document_id=document_id,
                    value=str(value),
                    field=field
                )

        for item in extracted_data.get("items", []):
            session.run(
                """
                MATCH (d:Document {id: $document_id})
                MERGE (i:Entity {name: $item, type: "item"})
                MERGE (d)-[:HAS_ITEM]->(i)
                """,
                document_id=document_id,
                item=str(item)
            )

    return document_id
