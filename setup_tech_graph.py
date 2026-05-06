from neo4j import GraphDatabase

NEO4J_URI = "neo4j+s://1aff6599.databases.neo4j.io"
NEO4J_USER = "1aff6599"
NEO4J_PASS = "DTQnaxZ_dz4noCNUpy4HBkclcmtZX9akIzQWBmf0AN8"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASS))

def run_query(query, params={}):
    with driver.session() as s:
        s.run(query, params)

print("Setting up Tech Companies Knowledge Graph...")

print("Creating companies...")
run_query("MERGE (c:Company {name: 'OpenAI'}) SET c.founded=2015, c.hq='San Francisco', c.valuation='$90B', c.type='AI Research'")
run_query("MERGE (c:Company {name: 'Anthropic'}) SET c.founded=2021, c.hq='San Francisco', c.valuation='$18B', c.type='AI Safety'")
run_query("MERGE (c:Company {name: 'Google'}) SET c.founded=1998, c.hq='Mountain View', c.valuation='$1.7T', c.type='Tech Giant'")
run_query("MERGE (c:Company {name: 'Microsoft'}) SET c.founded=1975, c.hq='Redmond', c.valuation='$2.8T', c.type='Tech Giant'")
run_query("MERGE (c:Company {name: 'Meta'}) SET c.founded=2004, c.hq='Menlo Park', c.valuation='$1.2T', c.type='Social Media'")
run_query("MERGE (c:Company {name: 'NVIDIA'}) SET c.founded=1993, c.hq='Santa Clara', c.valuation='$1.8T', c.type='Semiconductor'")
run_query("MERGE (c:Company {name: 'Hugging Face'}) SET c.founded=2016, c.hq='New York', c.valuation='$4.5B', c.type='AI Platform'")
run_query("MERGE (c:Company {name: 'Mistral AI'}) SET c.founded=2023, c.hq='Paris', c.valuation='$6B', c.type='AI Research'")
run_query("MERGE (c:Company {name: 'Amazon'}) SET c.founded=1994, c.hq='Seattle', c.valuation='$1.8T', c.type='Tech Giant'")
run_query("MERGE (c:Company {name: 'Apple'}) SET c.founded=1976, c.hq='Cupertino', c.valuation='$2.9T', c.type='Tech Giant'")

print("Creating people...")
run_query("MERGE (p:Person {name: 'Sam Altman'}) SET p.role='CEO', p.background='YC President'")
run_query("MERGE (p:Person {name: 'Dario Amodei'}) SET p.role='CEO', p.background='Former OpenAI VP'")
run_query("MERGE (p:Person {name: 'Daniela Amodei'}) SET p.role='President', p.background='Former OpenAI VP'")
run_query("MERGE (p:Person {name: 'Sundar Pichai'}) SET p.role='CEO', p.background='Google Engineer'")
run_query("MERGE (p:Person {name: 'Satya Nadella'}) SET p.role='CEO', p.background='Microsoft Engineer'")
run_query("MERGE (p:Person {name: 'Mark Zuckerberg'}) SET p.role='CEO', p.background='Harvard dropout'")
run_query("MERGE (p:Person {name: 'Jensen Huang'}) SET p.role='CEO', p.background='Chip designer'")
run_query("MERGE (p:Person {name: 'Greg Brockman'}) SET p.role='President', p.background='Stripe CTO'")
run_query("MERGE (p:Person {name: 'Ilya Sutskever'}) SET p.role='Co-founder', p.background='Deep learning pioneer'")
run_query("MERGE (p:Person {name: 'Elon Musk'}) SET p.role='Co-founder', p.background='Tesla SpaceX CEO'")

print("Creating products...")
run_query("MERGE (pr:Product {name: 'GPT-4'}) SET pr.type='LLM', pr.release=2023, pr.description='Most capable OpenAI model'")
run_query("MERGE (pr:Product {name: 'ChatGPT'}) SET pr.type='Chatbot', pr.release=2022, pr.description='Most popular AI chatbot'")
run_query("MERGE (pr:Product {name: 'Claude'}) SET pr.type='LLM', pr.release=2023, pr.description='Anthropic safety focused LLM'")
run_query("MERGE (pr:Product {name: 'Gemini'}) SET pr.type='LLM', pr.release=2023, pr.description='Google multimodal LLM'")
run_query("MERGE (pr:Product {name: 'Llama'}) SET pr.type='LLM', pr.release=2023, pr.description='Meta open source LLM'")
run_query("MERGE (pr:Product {name: 'Copilot'}) SET pr.type='Coding Assistant', pr.release=2021, pr.description='Microsoft AI coding tool'")
run_query("MERGE (pr:Product {name: 'DALL-E'}) SET pr.type='Image Generation', pr.release=2021, pr.description='OpenAI image generator'")
run_query("MERGE (pr:Product {name: 'Mistral 7B'}) SET pr.type='LLM', pr.release=2023, pr.description='Efficient open source model'")
run_query("MERGE (pr:Product {name: 'A100 GPU'}) SET pr.type='Hardware', pr.release=2020, pr.description='NVIDIA AI training GPU'")
run_query("MERGE (pr:Product {name: 'H100 GPU'}) SET pr.type='Hardware', pr.release=2022, pr.description='NVIDIA next gen AI GPU'")

print("Creating relationships...")
run_query("MATCH (p:Person {name:'Sam Altman'}), (c:Company {name:'OpenAI'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Greg Brockman'}), (c:Company {name:'OpenAI'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Ilya Sutskever'}), (c:Company {name:'OpenAI'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Elon Musk'}), (c:Company {name:'OpenAI'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Dario Amodei'}), (c:Company {name:'Anthropic'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Daniela Amodei'}), (c:Company {name:'Anthropic'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Dario Amodei'}), (c:Company {name:'OpenAI'}) MERGE (p)-[:WORKED_AT]->(c)")
run_query("MATCH (p:Person {name:'Sundar Pichai'}), (c:Company {name:'Google'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Satya Nadella'}), (c:Company {name:'Microsoft'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Mark Zuckerberg'}), (c:Company {name:'Meta'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Jensen Huang'}), (c:Company {name:'NVIDIA'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (c1:Company {name:'Microsoft'}), (c2:Company {name:'OpenAI'}) MERGE (c1)-[:INVESTED_IN {amount:'$13B'}]->(c2)")
run_query("MATCH (c1:Company {name:'Amazon'}), (c2:Company {name:'Anthropic'}) MERGE (c1)-[:INVESTED_IN {amount:'$4B'}]->(c2)")
run_query("MATCH (c1:Company {name:'Google'}), (c2:Company {name:'Anthropic'}) MERGE (c1)-[:INVESTED_IN {amount:'$300M'}]->(c2)")
run_query("MATCH (c1:Company {name:'Google'}), (c2:Company {name:'Hugging Face'}) MERGE (c1)-[:INVESTED_IN {amount:'$235M'}]->(c2)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'OpenAI'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'Anthropic'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'Google'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'Microsoft'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'Meta'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")
run_query("MATCH (c1:Company {name:'OpenAI'}), (c2:Company {name:'Microsoft'}) MERGE (c1)-[:PARTNERS_WITH]->(c2)")
run_query("MATCH (c1:Company {name:'OpenAI'}), (c2:Company {name:'Google'}) MERGE (c1)-[:COMPETES_WITH]->(c2)")
run_query("MATCH (c1:Company {name:'OpenAI'}), (c2:Company {name:'Anthropic'}) MERGE (c1)-[:COMPETES_WITH]->(c2)")
run_query("MATCH (c1:Company {name:'Google'}), (c2:Company {name:'Microsoft'}) MERGE (c1)-[:COMPETES_WITH]->(c2)")
run_query("MATCH (c:Company {name:'OpenAI'}), (pr:Product {name:'GPT-4'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'OpenAI'}), (pr:Product {name:'ChatGPT'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'OpenAI'}), (pr:Product {name:'DALL-E'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Anthropic'}), (pr:Product {name:'Claude'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Google'}), (pr:Product {name:'Gemini'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Meta'}), (pr:Product {name:'Llama'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Microsoft'}), (pr:Product {name:'Copilot'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Mistral AI'}), (pr:Product {name:'Mistral 7B'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'NVIDIA'}), (pr:Product {name:'A100 GPU'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'NVIDIA'}), (pr:Product {name:'H100 GPU'}) MERGE (c)-[:CREATED]->(pr)")

with driver.session() as s:
    companies = s.run("MATCH (c:Company) RETURN count(c) as c").single()["c"]
    people = s.run("MATCH (p:Person) RETURN count(p) as c").single()["c"]
    products = s.run("MATCH (pr:Product) RETURN count(pr) as c").single()["c"]
    rels = s.run("MATCH ()-[r]->() RETURN count(r) as c").single()["c"]

print(f"Companies: {companies}")
print(f"People: {people}")
print(f"Products: {products}")
print(f"Relationships: {rels}")
print("Tech Companies Knowledge Graph setup complete!")
driver.close()
