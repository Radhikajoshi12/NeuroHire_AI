
import os
from dotenv import load_dotenv
from fastmcp import FastMCP

from neurohire.github_service import get_github_summary

load_dotenv()

mcp = FastMCP("NeuroHire Public GitHub Intelligence")


@mcp.tool()
def inspect_public_github_profile(username: str) -> str:
    """
    Inspect public GitHub profile metadata and recently updated
    non-fork repositories.
    """

    token = os.getenv("GITHUB_TOKEN", "").strip() or None

    try:
        limit = int(os.getenv("GITHUB_REPO_LIMIT", "8"))
    except ValueError:
        limit = 8

    limit = max(1, min(limit, 20))

    return get_github_summary(username, token, limit)


if __name__ == "__main__":
    mcp.run()
