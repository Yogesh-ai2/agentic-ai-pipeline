# Agentic AI Pipeline

An AI agent that answers questions about the AI tech industry using a knowledge graph and vector search. Built based on the Neo4j Building Agents in Neo4j Aura certification.

## Tech Stack

- Neo4j Aura - cloud graph database
- Milvus - vector database
- Ollama with LLaMA 3.2 - local language model
- nomic-embed-text - embedding model
- LangChain and LangGraph - agent framework
- Gradio - web interface
- Docker - runs Milvus containers

## Tools

The agent has 8 tools it selects from based on the question:

- Calculator - math
- WebSearch - current news via DuckDuckGo
- Weather - live weather
- GeneralKnowledge - general questions
- SimilaritySearch - semantic search on Milvus
- CypherTemplate - fixed Neo4j graph queries
- Text2Cypher - dynamic Cypher query generation
- TechGraphRAG - vector and graph combined search

## Knowledge Base

- 20 companies, 19 people, 20 products, 58 relationships stored in Neo4j Aura
- 45 entities embedded in Milvus for semantic search

## How to Run

Install Docker, Python 3.11 and Ollama. Create a Neo4j Aura free instance and update the credentials in tools.py.

docker compose up -d
ollama pull llama3.2
ollama pull nomic-embed-text
python3.11 setup_tech_graph.py
python3.11 setup_tech_milvus.py
python3.11 expand_graph.py
python3.11 update_milvus.py
python3.11 app.py

Open http://localhost:8502 in your browser.

## Example Questions

- Who is the CEO of OpenAI?
- Who invested in Anthropic?
- Which companies did NVIDIA supply GPUs to?
- What companies did Google acquire?
- Who is Geoffrey Hinton?
- What is 15% of 90 billion?
- Weather in New York
