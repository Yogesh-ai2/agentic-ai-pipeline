from pymilvus import connections, Collection
from langchain_ollama import OllamaEmbeddings

print("Adding new entities to Milvus...")
connections.connect(host="localhost", port="19531")
collection = Collection("tech_companies")
collection.load()

embeddings = OllamaEmbeddings(model="nomic-embed-text")

new_documents = [
    {"name": "DeepMind", "type": "Company", "desc": "DeepMind is an AI research lab founded in 2010 in London. Acquired by Google in 2014. Created AlphaGo which beat world champion Go player and AlphaFold which solved protein folding. Led by Demis Hassabis."},
    {"name": "xAI", "type": "Company", "desc": "xAI is an AI research company founded by Elon Musk in 2023 in San Francisco. Created Grok LLM. Competes with OpenAI and Anthropic. Valued at 24 billion dollars."},
    {"name": "Perplexity", "type": "Company", "desc": "Perplexity is an AI search engine company founded in 2022 in San Francisco. Created Perplexity AI search product. Valued at 9 billion dollars. Competes with Google Search."},
    {"name": "Stability AI", "type": "Company", "desc": "Stability AI is an AI research company founded in 2019 in London. Created Stable Diffusion open source image generation model. Founded by Emad Mostaque."},
    {"name": "Cohere", "type": "Company", "desc": "Cohere is an AI platform company founded in 2019 in Toronto by Aidan Gomez. Created Command R enterprise LLM. Focuses on enterprise AI applications. Valued at 5 billion dollars."},
    {"name": "Scale AI", "type": "Company", "desc": "Scale AI is an AI data company founded in 2016 by Alexandr Wang who became youngest self-made billionaire. Provides data labeling and AI training data. Valued at 14 billion dollars."},
    {"name": "Bill Gates", "type": "Person", "desc": "Bill Gates co-founded Microsoft in 1975. Richest person in the world for many years. Now focuses on philanthropy through Bill and Melinda Gates Foundation. Pioneer of personal computing."},
    {"name": "Geoffrey Hinton", "type": "Person", "desc": "Geoffrey Hinton is known as the Godfather of deep learning. Won Turing Award. Worked at Google Brain. Left Google in 2023 to warn about AI dangers. Pioneer of neural networks and backpropagation."},
    {"name": "Yann LeCun", "type": "Person", "desc": "Yann LeCun is Chief AI Scientist at Meta. Pioneer of convolutional neural networks. Won Turing Award along with Geoffrey Hinton and Yoshua Bengio. Developed modern deep learning techniques."},
    {"name": "Demis Hassabis", "type": "Person", "desc": "Demis Hassabis is CEO and co-founder of DeepMind acquired by Google. Created AlphaGo and AlphaFold. Won Nobel Prize in Chemistry 2024 for AlphaFold protein structure prediction."},
    {"name": "Grok", "type": "Product", "desc": "Grok is a large language model created by xAI founded by Elon Musk in 2023. Integrated into X formerly Twitter platform. Competes with ChatGPT and Claude. Known for humor and real-time information access."},
    {"name": "AlphaFold", "type": "Product", "desc": "AlphaFold is an AI system created by DeepMind that solved the protein folding problem in 2020. Won Nobel Prize in Chemistry 2024. Predicted structure of over 200 million proteins. Major breakthrough in biology."},
    {"name": "Stable Diffusion", "type": "Product", "desc": "Stable Diffusion is an open source image generation model created by Stability AI in 2022. Can generate photorealistic images from text descriptions. Available for free download and local use."},
    {"name": "Whisper", "type": "Product", "desc": "Whisper is an open source speech recognition model created by OpenAI in 2022. Can transcribe and translate audio in multiple languages. Available for free on GitHub."},
    {"name": "Perplexity AI", "type": "Product", "desc": "Perplexity AI is an AI powered search engine that gives direct answers with citations. Uses LLMs to search the web and summarize results. Competes with Google Search and ChatGPT."},
]

entity_names = []
entity_types = []
descriptions = []
embedding_vectors = []

for doc in new_documents:
    vec = embeddings.embed_query(doc["desc"])
    entity_names.append(doc["name"])
    entity_types.append(doc["type"])
    descriptions.append(doc["desc"])
    embedding_vectors.append(vec)
    print(f"  Embedded: {doc['name']}")

collection.insert([entity_names, entity_types, descriptions, embedding_vectors])
collection.flush()
print(f"Total entities in Milvus: {collection.num_entities}")
print("Milvus update complete!")
