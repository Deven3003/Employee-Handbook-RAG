import numpy as np

from src.embeddings import model
from src.logger import logger

logger.info("Retrival Started.....")

def retrieve_chunks(query, index, chunks,top_k=3):
    logger.info("Query Recived   :%S:",query)
    query_embeddings =model.encode([query])

    query_vector = np.array(query_embeddings).astype("float32")

    distances, indices =index.search(query_vector, top_k)

    print("to check indices first",indices)

    retrieve_chunks =[]

    for index_number in indices[0]:
        if index_number != -1:
            retrieve_chunks.append(chunks[index_number])

    return retrieve_chunks, distances[0]