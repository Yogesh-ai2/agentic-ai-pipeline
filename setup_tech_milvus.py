from pymilvus import connections, Collection, FieldSchema, CollectionSchema, DataType, utility
from langchain_ollama import OllamaEmbeddings

print("Setting up Milvus for Tech Companies...")

connections.connect(host="localhost", port="19531")

if utility.has_collection("tech_companies"):
    utility.drop_collection("tech_companies")

fields = [
    FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
    FieldSchema(name="entity_name", dtype=DataType.VARCHAR, max_length=200),
    FieldSchema(name="entity_type", dtype=DataType.VARCHAR, max_length=50),
    FieldSchema(name="description", dtype=DataType.VARCHAR, max_length=2000),
    FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=768)
]

schema = CollectionSchema(fields=fields, description="Tech companies knowledge base")
collection = Collection("tech_companies", schema)

embeddings = OllamaEmbeddings(model="nomic-embed-text")

documents = [
    {"name": "OpenAI", "type": "Company", "desc": "OpenAI is an AI research company founded in 2015 in San Francisco. It created ChatGPT, GPT-4, and DALL-E. Microsoft invested 13 billion dollars. Sam Altman is CEO. Valued at 90 billion dollars."},
    {"name": "Anthropic", "type": "Company", "desc": "Anthropic is an AI safety company founded in 2021 by Dario and Daniela Amodei who left OpenAI. Created Claude AI assistant. Amazon invested 4 billion dollars. Google invested 300 million dollars. Valued at 18 billion dollars."},
    {"name": "Google", "type": "Company", "desc": "Google is a tech giant founded in 1998. Created Gemini LLM to compete with ChatGPT. Sundar Pichai is CEO. Invested in Anthropic and Hugging Face. Competes with Microsoft and OpenAI in AI."},
    {"name": "Microsoft", "type": "Company", "desc": "Microsoft is a tech giant founded in 1975 by Bill Gates. Satya Nadella is CEO. Invested 13 billion dollars in OpenAI. Created Copilot AI coding assistant. Competes with Google in AI and cloud."},
    {"name": "Meta", "type": "Company", "desc": "Meta formerly Facebook founded in 2004 by Mark Zuckerberg. Created Llama open source LLM. Competes with OpenAI and Google. Uses NVIDIA GPUs for AI training."},
    {"name": "NVIDIA", "type": "Company", "desc": "NVIDIA is a semiconductor company founded in 1993 by Jensen Huang. Created A100 and H100 GPUs used for AI training. Supplies GPUs to OpenAI, Google, Microsoft, Meta and Anthropic. Valued at 1.8 trillion dollars."},
    {"name": "Sam Altman", "type": "Person", "desc": "Sam Altman is CEO of OpenAI. Previously president of Y Combinator. Co-founded OpenAI with Greg Brockman, Ilya Sutskever and Elon Musk in 2015."},
    {"name": "Dario Amodei", "type": "Person", "desc": "Dario Amodei is CEO of Anthropic. Previously VP of Research at OpenAI. Left OpenAI in 2021 with his sister Daniela Amodei to found Anthropic focused on AI safety."},
    {"name": "Jensen Huang", "type": "Person", "desc": "Jensen Huang is CEO and co-founder of NVIDIA. Born in Taiwan. Created the GPU company that now powers most AI training in the world including at OpenAI Google and Microsoft."},
    {"name": "GPT-4", "type": "Product", "desc": "GPT-4 is the most capable language model from OpenAI released in 2023. Powers ChatGPT Plus and Microsoft Copilot. Multimodal model that can process text and images."},
    {"name": "Claude", "type": "Product", "desc": "Claude is the AI assistant created by Anthropic. Focuses on safety and helpfulness. Competes directly with ChatGPT from OpenAI. Available in Claude 1, 2 and 3 versions."},
    {"name": "Gemini", "type": "Product", "desc": "Gemini is Google multimodal large language model released in 2023 to compete with GPT-4. Available in Ultra, Pro and Nano versions. Integrated into Google Search and Workspace."},
    {"name": "Llama", "type": "Product", "desc": "Llama is Meta open source large language model. Available for free for research and commercial use. Used as base model by many companies including Hugging Face."},
    {"name": "Copilot", "type": "Product", "desc": "Microsoft Copilot is an AI coding assistant created in 2021. Powered by OpenAI GPT-4. Integrated into GitHub and Microsoft Office. Helps developers write code faster."},
    {"name": "H100 GPU", "type": "Product", "desc": "NVIDIA H100 is the most powerful AI training GPU released in 2022. Used by OpenAI, Google, Microsoft and Meta to train large language models. Costs around 30000 dollars each."},
]

print("Generating embeddings and inserting data...")
entity_names = []
entity_types = []
descriptions = []
embedding_vectors = []

for doc in documents:
    vec = embeddings.embed_query(doc["desc"])
    entity_names.append(doc["name"])
    entity_types.append(doc["type"])
    descriptions.append(doc["desc"])
    embedding_vectors.append(vec)
    print(f"  Embedded: {doc['name']}")

collection.insert([entity_names, entity_types, descriptions, embedding_vectors])

index_params = {
    "metric_type": "COSINE",
    "index_type": "IVF_FLAT",
    "params": {"nlist": 128}
}
collection.create_index("embedding", index_params)
collection.load()

print(f"Total entities inserted: {collection.num_entities}")
print("Milvus setup complete!")
