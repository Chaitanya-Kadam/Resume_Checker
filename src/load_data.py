from pathlib import Path
resume_path = Path("data/resumes")
job_path = Path("data/jobs")
resumes = {}
jobs = {}

for file in resume_path.glob("*.txt"):
    resumes[file.name] = file.read_text(encoding="utf-8")

for file in job_path.glob("*.txt"):
    jobs[file.name] = file.read_text(encoding="utf-8")

print("Resumes loaded:")
for name, text in resumes.items():
    print(f"\n{name}\n{text}")

print("\nJobs loaded:")
for name, text in jobs.items():
    print(f"\n{name}\n{text}")