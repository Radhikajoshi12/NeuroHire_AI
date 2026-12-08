
from github import Github, GithubException


def get_github_summary(
    username: str,
    token: str | None = None,
    repo_limit: int = 8
) -> str:

    username = username.strip()

    if not username:
        return "GitHub profile not provided."

    client = Github(login_or_token=token, per_page=100)

    try:
        user = client.get_user(username)

        lines = [
            f"Public GitHub profile: {user.login}",
            f"Public repositories: {user.public_repos}",
            f"Profile URL: https://github.com/{user.login}",
            "Recent non-fork repositories inspected:"
        ]

        repos = []

        for repo in user.get_repos(type="owner", sort="updated"):
            if repo.fork or repo.archived:
                continue

            repos.append(repo)

            if len(repos) >= max(1, min(repo_limit, 20)):
                break

        if not repos:
            lines.append("No eligible public non-fork repositories found.")

        for repo in repos:
            lines.append(
                f"- {repo.full_name} | "
                f"language: {repo.language or 'Not reported'} | "
                f"stars: {repo.stargazers_count} | "
                f"updated: {repo.updated_at.date()} | "
                f"description: {(repo.description or 'No description')[:300]} | "
                f"URL: {repo.html_url}"
            )

        return "\n".join(lines)

    except GithubException as exc:
        status = getattr(exc, "status", "unknown")

        if status == 404:
            return f"No public GitHub user found for '{username}'."

        if status == 403:
            return (
                "GitHub API rate limit or access restriction reached. "
                "Configure GITHUB_TOKEN to increase the API quota."
            )

        return f"GitHub API returned status {status}; lookup unavailable."

    except Exception as exc:
        return f"GitHub lookup failed: {exc}"

    finally:
        client.close()
