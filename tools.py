from langchain_core.tools import Tool
from langchain_ollama import OllamaEmbeddings, ChatOllama
from pymilvus import connections, Collection
from neo4j import GraphDatabase
import requests

uri = "neo4j+s://1aff6599.databases.neo4j.io"
auth = ("1aff6599", "DTQnaxZ_dz4noCNUpy4HBkclcmtZX9akIzQWBmf0AN8")


def calculator_tool(expression: str) -> str:
    try:
        allowed = set("0123456789+-*/().% ")
        if not all(c in allowed for c in expression):
            return "Invalid expression."
        return f"Result: {eval(expression)}"
    except Exception as e:
        return f"Error: {str(e)}"


def web_search_tool(query: str) -> str:
    try:
        from duckduckgo_search import DDGS
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
        if not results:
            return "No results."
        out = ""
        for r in results:
            out += f"\n{r['title']}: {r['body'][:200]}\n"
        return out
    except Exception as e:
        return f"Error: {str(e)}"


def weather_tool(city: str) -> str:
    try:
        r = requests.get(f"https://wttr.in/{city}?format=3", timeout=5)
        return r.text
    except Exception as e:
        return f"Error: {str(e)}"


def general_knowledge_tool(question: str) -> str:
    try:
        llm = ChatOllama(model="llama3.2", temperature=0)
        res = llm.invoke(question)
        return res.content
    except Exception as e:
        return f"Error: {str(e)}"


def similarity_search_tool(query: str) -> str:
    try:
        connections.connect(host="localhost", port="19531")
        col = Collection("tech_companies")
        col.load()
        emb = OllamaEmbeddings(model="nomic-embed-text")
        vec = emb.embed_query(query)
        hits = col.search(
            data=[vec],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 10}},
            limit=3,
            output_fields=["entity_name", "entity_type", "description"]
        )
        out = ""
        for h in hits[0]:
            out += f"\n{h.entity.get('entity_type')}: {h.entity.get('entity_name')}\n"
            out += f"{h.entity.get('description')}\n"
        return out
    except Exception as e:
        return f"Error: {str(e)}"


def cypher_template_tool(query: str) -> str:
    try:
        driver = GraphDatabase.driver(uri, auth=auth)
        q = query.lower()
        with driver.session() as s:

            if any(w in q for w in ["ceo", "leads", "founder", "founded", "head"]):
                name = query.split()[-1].strip("?.,")
                res = s.run("""
                    MATCH (p:Person)-[r:LEADS|COFOUNDED]->(c:Company)
                    WHERE toLower(c.name) CONTAINS toLower($name)
                    RETURN p.name as person, type(r) as role, c.name as company
                """, name=name)
                rows = res.data()
                if rows:
                    return "\n".join([f"{r['person']} {r['role']} {r['company']}" for r in rows])

            if any(w in q for w in ["invest", "funding", "backed"]):
                name = query.split()[-1].strip("?.,")
                res = s.run("""
                    MATCH (i)-[r:INVESTED_IN]->(c:Company)
                    WHERE toLower(c.name) CONTAINS toLower($name)
                    RETURN i.name as investor, r.amount as amount, c.name as company
                """, name=name)
                rows = res.data()
                if rows:
                    return "\n".join([f"{r['investor']} invested {r.get('amount') or ''} in {r['company']}" for r in rows])

            if any(w in q for w in ["compet", "rival", "vs"]):
                name = query.split()[-1].strip("?.,")
                res = s.run("""
                    MATCH (c:Company)-[:COMPETES_WITH]->(r:Company)
                    WHERE toLower(c.name) CONTAINS toLower($name)
                    RETURN c.name as company, r.name as rival
                """, name=name)
                rows = res.data()
                if rows:
                    return "\n".join([f"{r['company']} competes with {r['rival']}" for r in rows])

            if any(w in q for w in ["gpu", "supply", "supplies"]):
                res = s.run("""
                    MATCH (n:Company {name:'NVIDIA'})-[:SUPPLIES_GPU]->(c:Company)
                    RETURN c.name as company
                """)
                rows = res.data()
                if rows:
                    return "NVIDIA supplies GPUs to: " + ", ".join([r["company"] for r in rows])

            if any(w in q for w in ["product", "created", "built", "made"]):
                name = query.split()[-1].strip("?.,")
                res = s.run("""
                    MATCH (c:Company)-[:CREATED]->(p:Product)
                    WHERE toLower(c.name) CONTAINS toLower($name)
                    RETURN c.name as company, p.name as product, p.type as type
                """, name=name)
                rows = res.data()
                if rows:
                    return "\n".join([f"{r['company']} created {r['product']} ({r['type']})" for r in rows])

            if any(w in q for w in ["acqui", "bought", "purchased"]):
                name = query.split()[-1].strip("?.,")
                res = s.run("""
                    MATCH (c:Company)-[:ACQUIRED]->(a:Company)
                    WHERE toLower(c.name) CONTAINS toLower($name)
                    RETURN c.name as acquirer, a.name as acquired
                """, name=name)
                rows = res.data()
                if rows:
                    return "\n".join([f"{r['acquirer']} acquired {r['acquired']}" for r in rows])

        driver.close()
        return "No match found. Try Text2Cypher."
    except Exception as e:
        return f"Error: {str(e)}"


def text2cypher_tool(question: str) -> str:
    try:
        llm = ChatOllama(model="llama3.2", temperature=0)
        schema = """
        Nodes: Company(name, founded, hq, valuation, type),
               Person(name, role, background),
               Product(name, type, release, description)
        Relationships: LEADS, COFOUNDED, WORKED_AT, WORKS_AT,
                      INVESTED_IN, COMPETES_WITH, SUPPLIES_GPU,
                      CREATED, ACQUIRED, PARTNERS_WITH
        """
        prompt = f"""You are a Neo4j Cypher expert.
Generate ONLY a valid Cypher query for this question.
No explanation, no markdown, just the Cypher query.

Schema:
{schema}

Question: {question}

Cypher:"""
        res = llm.invoke(prompt)
        cypher = res.content.strip().replace("```cypher", "").replace("```", "").strip()
        driver = GraphDatabase.driver(uri, auth=auth)
        with driver.session() as s:
            rows = s.run(cypher).data()
        driver.close()
        if not rows:
            return "No results found."
        out = f"Query: {cypher}\n\nResults:\n"
        for r in rows[:10]:
            out += str(r) + "\n"
        return out
    except Exception as e:
        return f"Error: {str(e)}"


def tech_graphrag_tool(query: str) -> str:
    try:
        connections.connect(host="localhost", port="19531")
        col = Collection("tech_companies")
        col.load()
        emb = OllamaEmbeddings(model="nomic-embed-text")
        vec = emb.embed_query(query)
        hits = col.search(
            data=[vec],
            anns_field="embedding",
            param={"metric_type": "COSINE", "params": {"nprobe": 10}},
            limit=3,
            output_fields=["entity_name", "entity_type", "description"]
        )
        out = ""
        names = []
        for h in hits[0]:
            out += f"\n{h.entity.get('entity_type')}: {h.entity.get('entity_name')}\n{h.entity.get('description')}\n"
            names.append(h.entity.get("entity_name"))
        driver = GraphDatabase.driver(uri, auth=auth)
        out += "\nRelationships:\n"
        with driver.session() as s:
            for name in names:
                for r in s.run("MATCH (n {name: $name})-[rel]->(m) RETURN n.name as a, type(rel) as r, m.name as b LIMIT 5", name=name):
                    out += f"- {r['a']} {r['r']} {r['b']}\n"
                for r in s.run("MATCH (n)-[rel]->(m {name: $name}) RETURN n.name as a, type(rel) as r, m.name as b LIMIT 5", name=name):
                    out += f"- {r['a']} {r['r']} {r['b']}\n"
        driver.close()
        return out
    except Exception as e:
        return f"Error: {str(e)}"


def get_all_tools():
    return [
        Tool(name="Calculator", func=calculator_tool, description="Use for math calculations. Input should be a math expression like 15 * 847 or 100 / 4."),
        Tool(name="WebSearch", func=web_search_tool, description="Use for current news and recent events from the internet."),
        Tool(name="Weather", func=weather_tool, description="Use for current weather. Input should be a city name."),
        Tool(name="GeneralKnowledge", func=general_knowledge_tool, description="Use for general knowledge questions not related to tech companies. Input any question."),
        Tool(name="SimilaritySearch", func=similarity_search_tool, description="Use for semantic search about AI companies and products. Input a natural language query."),
        Tool(name="CypherTemplate", func=cypher_template_tool, description="Use for specific questions about tech companies: who leads, who invested, competitors, GPU suppliers, products created, acquisitions. Input question with company name."),
        Tool(name="Text2Cypher", func=text2cypher_tool, description="Use for complex graph questions about tech companies when CypherTemplate does not match. Input a natural language question."),
        Tool(name="TechGraphRAG", func=tech_graphrag_tool, description="Use for questions combining vector search and graph relationships about tech companies, people and products."),
    ]
