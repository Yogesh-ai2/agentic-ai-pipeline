from neo4j import GraphDatabase

NEO4J_URI = "neo4j+s://1aff6599.databases.neo4j.io"
NEO4J_USER = "1aff6599"
NEO4J_PASS = "DTQnaxZ_dz4noCNUpy4HBkclcmtZX9akIzQWBmf0AN8"

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASS))

def run_query(query, params={}):
    with driver.session() as s:
        s.run(query, params)

print("Expanding Knowledge Graph...")

print("Adding more companies...")
run_query("MERGE (c:Company {name: 'DeepMind'}) SET c.founded=2010, c.hq='London', c.valuation='$500M', c.type='AI Research'")
run_query("MERGE (c:Company {name: 'xAI'}) SET c.founded=2023, c.hq='San Francisco', c.valuation='$24B', c.type='AI Research'")
run_query("MERGE (c:Company {name: 'Perplexity'}) SET c.founded=2022, c.hq='San Francisco', c.valuation='$9B', c.type='AI Search'")
run_query("MERGE (c:Company {name: 'Stability AI'}) SET c.founded=2019, c.hq='London', c.valuation='$1B', c.type='AI Research'")
run_query("MERGE (c:Company {name: 'Cohere'}) SET c.founded=2019, c.hq='Toronto', c.valuation='$5B', c.type='AI Platform'")
run_query("MERGE (c:Company {name: 'Scale AI'}) SET c.founded=2016, c.hq='San Francisco', c.valuation='$14B', c.type='AI Data'")
run_query("MERGE (c:Company {name: 'Runway'}) SET c.founded=2018, c.hq='New York', c.valuation='$1.5B', c.type='AI Video'")
run_query("MERGE (c:Company {name: 'ElevenLabs'}) SET c.founded=2022, c.hq='New York', c.valuation='$1.1B', c.type='AI Voice'")
run_query("MERGE (c:Company {name: 'Inflection AI'}) SET c.founded=2022, c.hq='Palo Alto', c.valuation='$4B', c.type='AI Research'")
run_query("MERGE (c:Company {name: 'Tesla'}) SET c.founded=2003, c.hq='Austin', c.valuation='$800B', c.type='Electric Vehicles'")

print("Adding more people...")
run_query("MERGE (p:Person {name: 'Bill Gates'}) SET p.role='Co-founder', p.background='Microsoft founder'")
run_query("MERGE (p:Person {name: 'Larry Page'}) SET p.role='Co-founder', p.background='Google founder'")
run_query("MERGE (p:Person {name: 'Sergey Brin'}) SET p.role='Co-founder', p.background='Google founder'")
run_query("MERGE (p:Person {name: 'Yann LeCun'}) SET p.role='Chief AI Scientist', p.background='Deep learning pioneer'")
run_query("MERGE (p:Person {name: 'Geoffrey Hinton'}) SET p.role='AI Researcher', p.background='Godfather of deep learning'")
run_query("MERGE (p:Person {name: 'Andrew Ng'}) SET p.role='Founder', p.background='Coursera and DeepLearning.AI founder'")
run_query("MERGE (p:Person {name: 'Demis Hassabis'}) SET p.role='CEO', p.background='DeepMind co-founder'")
run_query("MERGE (p:Person {name: 'Aidan Gomez'}) SET p.role='CEO', p.background='Transformer paper co-author'")
run_query("MERGE (p:Person {name: 'Alexandr Wang'}) SET p.role='CEO', p.background='Youngest self-made billionaire'")
run_query("MERGE (p:Person {name: 'Elon Musk'}) SET p.role='CEO', p.background='Tesla SpaceX xAI founder'")

print("Adding more products...")
run_query("MERGE (pr:Product {name: 'Stable Diffusion'}) SET pr.type='Image Generation', pr.release=2022, pr.description='Open source image generation model by Stability AI'")
run_query("MERGE (pr:Product {name: 'Grok'}) SET pr.type='LLM', pr.release=2023, pr.description='xAI large language model by Elon Musk'")
run_query("MERGE (pr:Product {name: 'Gemma'}) SET pr.type='LLM', pr.release=2024, pr.description='Google open source lightweight LLM'")
run_query("MERGE (pr:Product {name: 'Whisper'}) SET pr.type='Speech Recognition', pr.release=2022, pr.description='OpenAI open source speech recognition model'")
run_query("MERGE (pr:Product {name: 'Perplexity AI'}) SET pr.type='AI Search', pr.release=2022, pr.description='AI powered search engine'")
run_query("MERGE (pr:Product {name: 'AlphaGo'}) SET pr.type='Game AI', pr.release=2016, pr.description='DeepMind AI that beat world champion Go player'")
run_query("MERGE (pr:Product {name: 'AlphaFold'}) SET pr.type='Protein Folding', pr.release=2020, pr.description='DeepMind AI that solved protein folding problem'")
run_query("MERGE (pr:Product {name: 'Command R'}) SET pr.type='LLM', pr.release=2024, pr.description='Cohere enterprise focused LLM'")
run_query("MERGE (pr:Product {name: 'Runway Gen-2'}) SET pr.type='Video Generation', pr.release=2023, pr.description='AI video generation model by Runway'")
run_query("MERGE (pr:Product {name: 'ElevenLabs Voice'}) SET pr.type='Voice AI', pr.release=2022, pr.description='AI voice cloning and generation'")

print("Adding more relationships...")
run_query("MATCH (p:Person {name:'Demis Hassabis'}), (c:Company {name:'DeepMind'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Elon Musk'}), (c:Company {name:'xAI'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Elon Musk'}), (c:Company {name:'Tesla'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Yann LeCun'}), (c:Company {name:'Meta'}) MERGE (p)-[:WORKS_AT]->(c)")
run_query("MATCH (p:Person {name:'Geoffrey Hinton'}), (c:Company {name:'Google'}) MERGE (p)-[:WORKED_AT]->(c)")
run_query("MATCH (p:Person {name:'Larry Page'}), (c:Company {name:'Google'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Sergey Brin'}), (c:Company {name:'Google'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Bill Gates'}), (c:Company {name:'Microsoft'}) MERGE (p)-[:COFOUNDED]->(c)")
run_query("MATCH (p:Person {name:'Aidan Gomez'}), (c:Company {name:'Cohere'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (p:Person {name:'Alexandr Wang'}), (c:Company {name:'Scale AI'}) MERGE (p)-[:LEADS]->(c)")
run_query("MATCH (c1:Company {name:'Google'}), (c2:Company {name:'DeepMind'}) MERGE (c1)-[:ACQUIRED]->(c2)")
run_query("MATCH (c1:Company {name:'Microsoft'}), (c2:Company {name:'Inflection AI'}) MERGE (c1)-[:ACQUIRED]->(c2)")
run_query("MATCH (c:Company {name:'DeepMind'}), (pr:Product {name:'AlphaGo'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'DeepMind'}), (pr:Product {name:'AlphaFold'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'xAI'}), (pr:Product {name:'Grok'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Stability AI'}), (pr:Product {name:'Stable Diffusion'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Google'}), (pr:Product {name:'Gemma'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'OpenAI'}), (pr:Product {name:'Whisper'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Perplexity'}), (pr:Product {name:'Perplexity AI'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Cohere'}), (pr:Product {name:'Command R'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'Runway'}), (pr:Product {name:'Runway Gen-2'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c:Company {name:'ElevenLabs'}), (pr:Product {name:'ElevenLabs Voice'}) MERGE (c)-[:CREATED]->(pr)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'xAI'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")
run_query("MATCH (c1:Company {name:'NVIDIA'}), (c2:Company {name:'DeepMind'}) MERGE (c1)-[:SUPPLIES_GPU]->(c2)")

with driver.session() as s:
    companies = s.run("MATCH (c:Company) RETURN count(c) as c").single()["c"]
    people = s.run("MATCH (p:Person) RETURN count(p) as c").single()["c"]
    products = s.run("MATCH (pr:Product) RETURN count(pr) as c").single()["c"]
    rels = s.run("MATCH ()-[r]->() RETURN count(r) as c").single()["c"]

print(f"Companies: {companies}")
print(f"People: {people}")
print(f"Products: {products}")
print(f"Relationships: {rels}")
print("Knowledge Graph expansion complete!")
driver.close()
