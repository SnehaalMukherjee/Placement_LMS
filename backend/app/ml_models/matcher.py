from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def find_best_job_matches(student_skills: list, job_descriptions: list[dict]):
    """
    Matches a student's skills to a list of job descriptions.
    student_skills: ["Python", "Machine Learning", "FastAPI"]
    job_descriptions: [{"id": 1, "desc": "..."}, {"id": 2, "desc": "..."}]
    """
    skill_string = ", ".join(student_skills)
    student_embedding = model.encode(skill_string, convert_to_tensor=True)

    job_texts = [job['description'] for job in job_descriptions]
    job_embeddings = model.encode(job_texts, convert_to_tensor=True)

    # Find the cosine similarity between the student's skills and all job descriptions
    cosine_scores = util.cos_sim(student_embedding, job_embeddings)

    # Get top 5 matches
    top_matches = cosine_scores[0].topk(5)
    
    recommendations = []
    for score, idx in zip(top_matches.values, top_matches.indices):
        job_id = job_descriptions[idx]['job_id']
        recommendations.append({"job_id": job_id, "match_score": round(score.item(), 2)})
        
    return recommendations