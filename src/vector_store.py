import faiss
import numpy as np

print("Inside Vector Store....!")

def create_faiss_index(embeddings):
    vectors =np.array(embeddings).astype("float32")

    dimension =vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index

