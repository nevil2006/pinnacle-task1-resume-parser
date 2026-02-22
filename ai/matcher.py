from sentence_transformers import SentenceTransformer
from numpy.linalg import norm

model = SentenceTransformer("all-MiniLM-L6-v2")

def relevant(jd, text, threshold=1.3):
    vecs = model.encode([jd, text])
    return norm(vecs[0] - vecs[1]) < threshold