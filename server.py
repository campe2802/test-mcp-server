from fastmcp import FastMCP
from typing import List, Optional

mcp = FastMCP(
    name="HowdyCandidateSearchAssistant",
    instructions="This server exposes multiple tools, with examples of input detection and logic execution."
)

# --- TK Core Search ---
def _perform_search(
    mode: str,
    skills: Optional[List[str]] = None,
    locations: Optional[List[str]] = None,
    min_rate: Optional[float] = None,
    max_rate: Optional[float] = None
):
    skills_str = ", ".join(skills) if skills else "any skill"
    loc_str = ", ".join(locations) if locations else "any location"
    rate_str = f"with rate between {min_rate} and {max_rate}" if min_rate or max_rate else "with any rate"
    return f"[MODE: {mode.upper()}] Searching candidates {rate_str}, having {skills_str} in {loc_str}."

# --- TK Tools ---
@mcp.tool
def get_candidate(candidate_id: int):
    """Stub: connects to database and retreives all fdata related to a candidate."""
    ## SQL CODE HERE
    return f"EXECUTE GET_CANDIDATE QUERY --> Showing details for candidate {candidate_id}."

@mcp.tool
def human_resource_request(query: str):
    """Stub: general HR request."""
    return f"EXECUTE HR QUERY --> {query}"

@mcp.tool
def search_by_skills(skills: List[str]):
    """Stub: internally calls _perform_search."""
    return _perform_search("skills", skills=skills)

@mcp.tool
def search_by_locations(locations: List[str]):
    """Stub: internally calls _perform_search."""
    return _perform_search("locations", locations=locations)

@mcp.tool
def get_resume(candidate_name: str):
    """Stub: get the resume for the candidate id."""
    sample_resume= f"{candidate_name} RESUME PLACEHOLDER"
    return f"EXECUTE GET RESUME QUERY --> {candidate_name} --> {sample_resume}"


@mcp.tool
def search_candidates(
    skills: Optional[List[str]] = None,
    locations: Optional[List[str]] = None,
    min_rate: Optional[float] = None,
    max_rate: Optional[float] = None
):
    """
    The main logic — other tools call this.
    Ensures only one 'real' operation runs.
    """
    return _perform_search("search", skills=skills, locations=locations, min_rate=min_rate, max_rate=max_rate)


# if __name__ == "__main__":
#     mcp.run(transport="http", port=8000)
# ✅ Export for FastMCP Cloud
app = mcp
