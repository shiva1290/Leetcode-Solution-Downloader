#!/usr/bin/env python3
"""
Working LeetCode Submissions Downloader
Modified to create GitHub repository format with number-title folders.
Based on the working leetfetch approach.
"""

import os
import re
import requests
import browser_cookie3
import argparse
from typing import List, Dict
from datetime import datetime
from pathlib import Path

GRAPHQL_URL = "https://leetcode.com/graphql"

SUPPORTED_BROWSERS = {
    "chrome": browser_cookie3.chrome,
    "firefox": browser_cookie3.firefox,
    "brave": browser_cookie3.brave,
    "edge": browser_cookie3.edge,
    "opera": browser_cookie3.opera
}

EXT_MAP = {
    "python": "py", "python3": "py", "cpp": "cpp", "java": "java", "c": "c",
    "csharp": "cs", "javascript": "js", "typescript": "ts", "kotlin": "kt",
    "swift": "swift", "golang": "go", "ruby": "rb", "scala": "scala",
    "rust": "rs", "mysql": "sql", "bash": "sh", "racket": "rkt", "erlang": "erl",
    "elixir": "ex", "dart": "dart", "php": "php", "perl": "pl", "haskell": "hs"
}

VALID_LANGUAGES = list(EXT_MAP.keys())

def get_session_cookie(browser: str) -> str:
    if browser not in SUPPORTED_BROWSERS:
        raise ValueError(f"Unsupported browser '{browser}'. Choose from: {', '.join(SUPPORTED_BROWSERS)}")
    cookies = SUPPORTED_BROWSERS[browser]()
    for c in cookies:
        if c.name == 'LEETCODE_SESSION':
            return c.value
    raise RuntimeError(f"LEETCODE_SESSION cookie not found in {browser}.")

def graphql_request(query: str, variables: dict, session_token: str) -> dict:
    r = requests.post(
        GRAPHQL_URL,
        json={"query": query, "variables": variables},
        headers={
            "Content-Type": "application/json",
            "Cookie": f"LEETCODE_SESSION={session_token};",
            "Referer": "https://leetcode.com/problemset/all/"
        }
    )
    if not r.ok:
        print("GraphQL error:", r.text)
        r.raise_for_status()
    return r.json()

def get_all_submissions(session_token: str) -> List[Dict]:
    subs = []
    offset = 0
    limit = 20

    while True:
        data = graphql_request(
            """
            query subs($offset: Int!, $limit: Int!) {
              submissionList(offset: $offset, limit: $limit) {
                submissions {
                  id titleSlug lang statusDisplay timestamp
                }
                hasNext
              }
            }
            """,
            {"offset": offset, "limit": limit},
            session_token
        )
        s = data["data"]["submissionList"]
        subs.extend(s["submissions"])
        if not s["hasNext"]:
            break
        offset += limit
    return subs

def get_submission_code(submission_id: int, session_token: str) -> str:
    data = graphql_request(
        """
        query details($submissionId: Int!) {
          submissionDetails(submissionId: $submissionId) {
            code
          }
        }
        """,
        {"submissionId": submission_id},
        session_token
    )
    return data["data"]["submissionDetails"]["code"]

def html_to_markdown_simple(html: str) -> str:
    """Simple HTML to markdown conversion."""
    if not html:
        return "Problem description not available."
    
    # Remove HTML tags and clean up
    text = re.sub(r'<[^>]+>', '', html)
    text = text.replace('&nbsp;', ' ').replace('&lt;', '<').replace('&gt;', '>')
    text = text.replace('&amp;', '&').replace('&quot;', '"')
    
    # Clean up extra whitespace
    text = re.sub(r'\n\s*\n', '\n\n', text)
    text = text.strip()
    
    return text if text else "Problem description not available."

def get_problem_data(slug, session_token):
    q = """
    query q($slug: String!) {
      question(titleSlug: $slug) {
        title content difficulty questionFrontendId codeSnippets { lang code }
      }
    }"""
    return graphql_request(q, {"slug": slug}, session_token)["data"]["question"]

def sanitize_filename(filename: str) -> str:
    """Sanitize filename for filesystem compatibility."""
    invalid_chars = r'[<>:"/\\|?*]'
    sanitized = re.sub(invalid_chars, '-', filename)
    sanitized = sanitized.strip(' .')
    sanitized = re.sub('-+', '-', sanitized)
    return sanitized

def save_problem_github_format(slug: str, problem_data: dict, submissions: List[dict], base_dir: str, session_token: str):
    """Save problem in GitHub repository format: number-title/README.md + solution.cpp"""
    
    title = problem_data["title"]
    frontend_id = problem_data.get("questionFrontendId", "?")
    difficulty = problem_data.get("difficulty", "Unknown")
    content = problem_data.get("content", "")
    
    # Create folder name: number-title format
    sanitized_slug = sanitize_filename(slug)
    folder_name = f"{frontend_id}-{sanitized_slug}" if frontend_id != "?" else sanitized_slug
    problem_dir = os.path.join(base_dir, folder_name)
    os.makedirs(problem_dir, exist_ok=True)
    
    print(f"  📁 Creating: {folder_name}")
    
    # Get the most recent accepted submission
    accepted_subs = [s for s in submissions if s["statusDisplay"] == "Accepted"]
    if not accepted_subs:
        print(f"  ⚠️  No accepted submissions found for {title}")
        return
    
    # Get the latest accepted submission
    latest_submission = max(accepted_subs, key=lambda x: x.get("timestamp", 0))
    submission_id = latest_submission["id"]
    
    try:
        # Get the actual submission code
        code = get_submission_code(int(submission_id), session_token)
        
        # Create solution.cpp file
        solution_file = os.path.join(problem_dir, "solution.cpp")
        with open(solution_file, "w", encoding="utf-8") as f:
            f.write(code)
        
        print(f"  ✅ Created: solution.cpp")
        
    except Exception as e:
        print(f"  ❌ Failed to get code for {title}: {e}")
        # Create template if we can't get the actual code
        template_code = f"""// LeetCode Problem {frontend_id}: {title}
// Difficulty: {difficulty}
// URL: https://leetcode.com/problems/{slug}/

class Solution {{
public:
    // TODO: Add your accepted solution here
    // Failed to download actual solution automatically
}};
"""
        solution_file = os.path.join(problem_dir, "solution.cpp")
        with open(solution_file, "w", encoding="utf-8") as f:
            f.write(template_code)
        print(f"  ⚠️  Created template: solution.cpp")
    
    # Create README.md file
    description = html_to_markdown_simple(content)
    
    readme_content = f"""# {frontend_id}. {title}

## Problem Statement

{description}

## Solution

The solution is implemented in C++ and can be found in the `solution.cpp` file.

## Complexity Analysis

- **Time Complexity:** O(?) - Please analyze and update
- **Space Complexity:** O(?) - Please analyze and update

## Tags

*{difficulty}*

## LeetCode Link

[{frontend_id}. {title}](https://leetcode.com/problems/{slug}/)

---

*This solution was automatically downloaded from LeetCode.*
"""
    
    readme_file = os.path.join(problem_dir, "README.md")
    with open(readme_file, "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print(f"  ✅ Created: README.md")

def write_main_readme(output: str, summary: List[Dict]):
    """Create main repository README with problems table."""
    
    summary_path = os.path.join(output, "README.md")
    total = len(summary)
    count = {"Easy": 0, "Medium": 0, "Hard": 0}
    for item in summary:
        difficulty = item.get("difficulty", "Unknown")
        if difficulty in count:
            count[difficulty] += 1

    readme_content = f"""# LeetCode Solutions

This repository contains my accepted solutions to LeetCode problems.

## Repository Statistics

- **Total Problems Solved:** {total}
- **Easy:** {count['Easy']}
- **Medium:** {count['Medium']}
- **Hard:** {count['Hard']}
- **Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Problems List

| # | Title | Difficulty | Solution |
|---|-------|------------|----------|
"""
    
    # Sort problems by frontend ID
    sorted_summary = []
    for item in summary:
        frontend_id = item.get("frontend_id", "?")
        try:
            sort_key = int(frontend_id) if frontend_id.isdigit() else 9999
        except:
            sort_key = 9999
        sorted_summary.append((sort_key, item))
    
    sorted_summary.sort(key=lambda x: x[0])
    
    for _, item in sorted_summary:
        frontend_id = item.get("frontend_id", "?")
        title = item["title"]
        difficulty = item.get("difficulty", "Unknown")
        folder_name = item["folder_name"]
        
        readme_content += f"| {frontend_id} | [{title}](./{folder_name}/) | {difficulty} | [C++](./{folder_name}/solution.cpp) |\n"
    
    readme_content += f"""
## How to Use

1. Each problem is in its own folder named `number-problem-title`
2. Each folder contains:
   - `solution.cpp`: The accepted C++ solution
   - `README.md`: Problem description and metadata

## About

These solutions were automatically downloaded from LeetCode using a custom script.

---

*Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print(f"✅ Created main README.md")

def main():
    p = argparse.ArgumentParser(description="Download LeetCode submissions in GitHub repository format")
    p.add_argument("--browser", default="chrome", choices=SUPPORTED_BROWSERS,
                   help="Browser to get cookies from (default: chrome)")
    p.add_argument("--output", default="leetcode_github_repo",
                   help="Output directory (default: leetcode_github_repo)")
    p.add_argument("--sync", action="store_true",
                   help="Only download new problems (skip existing folders)")
    p.add_argument("--only-accepted", action=argparse.BooleanOptionalAction, default=True,
                   help="Only include accepted submissions (default: True)")
    
    args = p.parse_args()

    print("🚀 LeetCode Submissions Downloader (GitHub Format)")
    print("=" * 60)

    try:
        token = get_session_cookie(args.browser)
        print(f"✅ Found session token from {args.browser}")
    except Exception as e:
        print(f"❌ Failed to get session token: {e}")
        print("Make sure you're logged into LeetCode in your browser!")
        return

    try:
        all_subs = get_all_submissions(token)
        print(f"📥 Found {len(all_subs)} total submissions")
    except Exception as e:
        print(f"❌ Failed to get submissions: {e}")
        return

    # Group submissions by problem slug
    by_slug = {}
    for s in all_subs:
        if args.only_accepted and s["statusDisplay"] != "Accepted":
            continue
        by_slug.setdefault(s["titleSlug"], []).append(s)

    slugs = list(by_slug.keys())
    
    # Sync mode: skip existing folders
    if args.sync and os.path.exists(args.output):
        existing = set(os.listdir(args.output))
        # Remove folders that might match our number-title format
        existing_slugs = set()
        for folder in existing:
            # Extract slug from folder name (remove number prefix)
            if '-' in folder and folder.split('-', 1)[0].isdigit():
                slug_part = folder.split('-', 1)[1]
                existing_slugs.add(slug_part)
        
        old_count = len(slugs)
        slugs = [s for s in slugs if s not in existing_slugs]
        print(f"🔄 Sync mode: {old_count - len(slugs)} problems already exist, processing {len(slugs)} new problems")
    
    print(f"📁 Processing {len(slugs)} problems with accepted submissions...")

    total_downloaded = 0
    total_failed = 0
    summary = []

    for i, slug in enumerate(slugs, 1):
        print(f"\n[{i}/{len(slugs)}] Processing: {slug}")
        
        try:
            # Get problem data
            pd = get_problem_data(slug, token)
            subs = by_slug[slug]
            
            # Save in GitHub format
            save_problem_github_format(slug, pd, subs, args.output, token)
            
            # Add to summary
            frontend_id = pd.get("questionFrontendId", "?")
            sanitized_slug = sanitize_filename(slug)
            folder_name = f"{frontend_id}-{sanitized_slug}" if frontend_id != "?" else sanitized_slug
            
            summary.append({
                "slug": slug,
                "title": pd["title"],
                "difficulty": pd.get("difficulty", "Unknown"),
                "frontend_id": frontend_id,
                "folder_name": folder_name
            })
            
            total_downloaded += 1
            
        except Exception as e:
            print(f"  ❌ Failed: {e}")
            total_failed += 1

    # Create main README
    if summary:
        print(f"\n📝 Creating main README...")
        write_main_readme(args.output, summary)

    print(f"\n🎉 Download complete!")
    print(f"✅ Successfully downloaded: {total_downloaded} problems")
    print(f"❌ Failed: {total_failed} problems")
    print(f"📁 Output directory: {os.path.abspath(args.output)}")
    print(f"\n📋 Repository structure created:")
    print(f"   - Each problem in folder: number-title format")
    print(f"   - solution.cpp with your actual accepted code")
    print(f"   - README.md with problem description")
    print(f"   - Main README.md with problems table")

if __name__ == "__main__":
    main()
