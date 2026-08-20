#from loader import load_pdf
#from chunker import create_chunks
#from embeddings import create_embeddings
#from vector_store import create_faiss_index
from retriever import retrieve_chunks
from generator import generate_answer

# print("inside main")
# pdf_path ="../data/documents/DKT-Employee-Handbook-12.23.pdf"
# print("PATH for PDF LOADER IS ::",pdf_path)
# text = load_pdf(pdf_path)

# chunks = create_chunks(text)

         
# embeddings = create_embeddings(chunks)

# print("Total Charecters ::",len(text))
# print("Total chunks ::",len(chunks))
# print("Total embeddings ::",len(embeddings))
# print("Vecor Dimensions ::",len(embeddings[0]))

# index =create_faiss_index(embeddings)

# print("FAISS vectors ::",index.ntotal)

# query = input("Please Ask your Query ::::")

#retrive relevant chunks

retrieved_chunks,distance = retrieve_chunks(
    query,
    index,
    chunks,
    top_k=3
)

#Display result

#print("\nQuestion::",query)

#print("\n----Retrive Chunks----")

#for i,chunk in enumerate(retrieved_chunks):
#    print(f"\nchunk {i+1}")
#    print("Distance ::",distance[i])
#    print(chunk)

#Generate answer using Groq.

answer =generate_answer(
    query,
    retrieved_chunks
)
print("\nQuestion::",query)

print("\n=============================================")
print("\nRAG ANSWER::")
print("\n=============================================")
print(answer)