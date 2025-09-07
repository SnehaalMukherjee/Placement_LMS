from sentence_transformers import SentenceTransformer, util

# This model will be downloaded on first run.
# It's a good practice to run this file once to ensure the model is cached.
try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Could not load SentenceTransformer model. Ensure you have internet. Error: {e}")
    model = None

def grade_subjective_answer(model_answer: str, student_answer: str) -> float:
    """Calculates semantic similarity and returns a score from 0 to 100."""
    if not model:
        return 0.0

    embedding1 = model.encode(model_answer, convert_to_tensor=True)
    embedding2 = model.encode(student_answer, convert_to_tensor=True)

    cosine_scores = util.cos_sim(embedding1, embedding2)
    score = (cosine_scores.item() + 1) / 2 * 100
    
    return round(score, 2)