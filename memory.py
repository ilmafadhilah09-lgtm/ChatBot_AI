import chromadb

client = chromadb.Client()

memory = client.create_collection("jarvis")


def save(text):

    memory.add(
        documents=[text],
        ids=[str(hash(text))]
    )


def search(query):

    results = memory.query(
        query_texts=[query],
        n_results=3
    )

    return results["documents"]