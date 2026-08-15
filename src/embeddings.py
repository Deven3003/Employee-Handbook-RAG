from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(chunks):
    embeddings =model.encode(chunks)

    return embeddings

#sample ="Employees are entitle to annual leave according to company policy"

#embedding =model.encode(sample)

#print("vector:",embedding)
#print("vector Dimemsion:",len(embedding))