import os
import random
import subprocess
import time

TOKEN = os.environ["GH_PAT"]
BRANCH = "auto-commit"
FOLDER = "auto commit"

with open("repos.txt") as f:
    repos = [r.strip() for r in f if r.strip()]

repo = random.choice(repos)
repo_name = repo.split("/")[-1]
commit_count = random.randint(3, 5)

print(f"Chosen repo: {repo}")
print(f"Commits today: {commit_count}")

clone_url = f"https://x-access-token:{TOKEN}@github.com/{repo}.git"
subprocess.run(["git", "clone", clone_url], check=True)

os.chdir(repo_name)

subprocess.run(["git", "config", "user.name", "avviiiral"], check=True)
subprocess.run(["git", "config", "user.email", "aviralgoyal739@gmail.com"], check=True)

# Reuse the bot branch if it exists, otherwise start it from the default branch
exists = subprocess.run(["git", "rev-parse", "--verify", "-q", f"origin/{BRANCH}"]).returncode == 0
start = [f"origin/{BRANCH}"] if exists else []
subprocess.run(["git", "checkout", "-b", BRANCH, *start], check=True)
os.makedirs(FOLDER, exist_ok=True)

# Make sure origin always uses the token
subprocess.run(
    ["git", "remote", "set-url", "origin", clone_url],
    check=True
)

for i in range(commit_count):
    filename = os.path.join(FOLDER, f"auto_{int(time.time())}_{i}.txt")
    with open(filename, "w") as f:
        f.write(f"Auto commit {i+1}\n")

    subprocess.run(["git", "add", FOLDER], check=True)
    subprocess.run(["git", "commit", "-m", f"auto commit {i+1}"], check=True)

    time.sleep(random.randint(60, 300))

subprocess.run(["git", "push", "origin", BRANCH], check=True)
