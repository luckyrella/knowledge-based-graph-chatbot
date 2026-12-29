# Neo4j Graph Database Module

This module manages the connection, synchronization, and querying of the Neo4j graph database.

## Contents
- `neo4j_service.py`: Neo4j driver connection manager and Cypher query service.
- `sync_to_neo4j.py`: Script to synchronize JSON datasets (`college_data.json` and `faculty_data.json`) directly into Neo4j nodes and relationships.

## Quick Setup

1. Add your Neo4j instance credentials to `.env`:
   ```env
   NEO4J_URI=neo4j+s://<your-instance-id>.databases.neo4j.io
   NEO4J_USERNAME=neo4j
   NEO4J_PASSWORD=<your-neo4j-password>
   NEO4J_DATABASE=neo4j
   ```

2. Run the sync script to populate the graph:
   ```bash
   python database/neo4j/sync_to_neo4j.py
   ```

3. Query the graph in Neo4j Browser or Bloom:
   ```cypher
   MATCH (d:Department)-[r:HAS_FACULTY]->(f:Faculty)
   RETURN d, r, f
   LIMIT 50;
   ```
