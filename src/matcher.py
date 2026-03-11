from pathlib import Path
from sentence_transformers import SentenceTransformer, util

resume_path = Path("data/resumes")
job_path = Path("data/jobs")

resumes = {}
jobs = {}

for file in resume_path.glob("*.txt"):
    resumes[file.name] = file.read_text(encoding="utf-8").strip()

for file in job_path.glob("*.txt"):
    jobs[file.name] = file.read_text(encoding="utf-8").strip()
model = SentenceTransformer("all-MiniLM-L6-v2")

job_name = "job1.txt"
job_text = jobs[job_name]

resume_names = list(resumes.keys())
resume_texts = list(resumes.values())

job_embedding = model.encode(job_text, convert_to_tensor=True)
resume_embeddings = model.encode(resume_texts, convert_to_tensor=True)

scores = util.cos_sim(job_embedding, resume_embeddings)[0]

results = []
for name, score in zip(resume_names, scores):
    results.append((name, float(score)))

results.sort(key=lambda x: x[1], reverse=True)

print(f"\nRanking for {job_name}:\n")
for name, score in results:
    print(f"{name}: {score:.4f}")