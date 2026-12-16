#!/usr/bin/env python3
"""로컬 파일을 GitHub API(createCommitOnBranch)로 main 에 커밋한다.

API 로 만든 커밋은 GitHub 이 서명하므로 Verified 로 남는다 (작성자: gh 로그인 계정).
성공하면 로컬 변경을 되돌리고 원격을 pull 해서 작업 트리를 맞춘다.

사용:
  python3 scripts/api_commit.py -m "제목" [-b "본문"] 파일 [파일 ...]
  python3 scripts/api_commit.py -m "제목" --delete 경로 ...
"""
import argparse
import base64
import json
import os
import subprocess
import sys

MUTATION = """
mutation($input: CreateCommitOnBranchInput!) {
  createCommitOnBranch(input: $input) { commit { oid url } }
}
"""


def run(*cmd, input_text=None):
    r = subprocess.run(cmd, input=input_text, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"실패: {' '.join(cmd)}\n{r.stderr.strip()}")
    return r.stdout.strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-m", "--message", required=True)
    p.add_argument("-b", "--body", default="")
    p.add_argument("--branch", default="main")
    p.add_argument("--delete", nargs="*", default=[])
    p.add_argument("files", nargs="*")
    a = p.parse_args()
    if not a.files and not a.delete:
        sys.exit("커밋할 파일이 없습니다")

    root = run("git", "rev-parse", "--show-toplevel")
    os.chdir(root)
    repo = run("gh", "repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner")
    run("git", "fetch", "-q", "origin", a.branch)
    head = run("git", "rev-parse", f"origin/{a.branch}")

    additions = []
    for f in a.files:
        with open(f, "rb") as fh:
            additions.append({"path": f, "contents": base64.b64encode(fh.read()).decode()})

    payload = {
        "query": MUTATION,
        "variables": {"input": {
            "branch": {"repositoryNameWithOwner": repo, "branchName": a.branch},
            "message": {"headline": a.message, "body": a.body},
            "expectedHeadOid": head,
            "fileChanges": {"additions": additions,
                            "deletions": [{"path": d} for d in a.delete]},
        }},
    }
    out = json.loads(run("gh", "api", "graphql", "--input", "-", input_text=json.dumps(payload)))
    if out.get("errors"):
        sys.exit(f"API 오류: {out['errors']}")
    commit = out["data"]["createCommitOnBranch"]["commit"]

    # 로컬을 원격과 맞춘다: 방금 올린 파일의 로컬 변경을 치우고 pull
    tracked = set(run("git", "ls-files").splitlines())
    for f in a.files:
        if f in tracked:
            run("git", "checkout", "HEAD", "--", f)
        else:
            os.remove(f)
    run("git", "pull", "-q", "--ff-only", "origin", a.branch)
    print(commit["url"])


if __name__ == "__main__":
    main()
