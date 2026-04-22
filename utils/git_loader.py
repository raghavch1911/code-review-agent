import os
from git import Repo

def clone_repository(repo_url):
    repo_name = repo_url.split("/")[-1].replace(".git", "")
    save_path = os.path.join("repos", repo_name)

    # If already exists, reuse it
    if os.path.exists(save_path):
        return repo_name, save_path

    # First time clone
    Repo.clone_from(repo_url, save_path)

    return repo_name, save_path