#!/usr/bin/env python3
"""
Demo script to show how to use the LeetCode downloader
"""

import subprocess
import sys
from pathlib import Path

def main():
    print("🎯 LeetCode Solutions Downloader Demo")
    print("=" * 50)
    print()
    
    print("This demo will show you how to use the LeetCode downloader.")
    print()
    
    print("📋 Prerequisites:")
    print("1. Make sure you're logged into LeetCode in your browser")
    print("2. Install dependencies: pip install -r requirements.txt")
    print()
    
    print("🚀 Basic Usage:")
    print("python leetcode_downloader.py")
    print()
    
    print("🔧 Advanced Options:")
    print("python leetcode_downloader.py --browser firefox --output my_solutions")
    print("python leetcode_downloader.py --sync  # Only download new problems")
    print()
    
    print("📁 Output Structure:")
    print("leetcode_github_repo/")
    print("├── README.md")
    print("├── 1-two-sum/")
    print("│   ├── README.md")
    print("│   └── solution.cpp")
    print("├── 2-add-two-numbers/")
    print("│   ├── README.md")
    print("│   └── solution.cpp")
    print("└── ...")
    print()
    
    # Check if solutions already exist
    solutions_dir = Path("leetcode_solutions")
    if solutions_dir.exists():
        problem_count = len(list(solutions_dir.iterdir())) - 1  # Subtract 1 for README.md
        print(f"✅ Found existing solutions: {problem_count} problems downloaded")
        print(f"📁 Location: {solutions_dir.absolute()}")
        print()
        
        response = input("Would you like to see a sample solution? (y/n): ").lower().strip()
        if response in ['y', 'yes']:
            # Show a sample problem
            sample_dirs = [d for d in solutions_dir.iterdir() if d.is_dir()]
            if sample_dirs:
                sample_dir = sample_dirs[0]
                print(f"\n📄 Sample: {sample_dir.name}")
                
                readme_file = sample_dir / "README.md"
                if readme_file.exists():
                    print("\n--- README.md ---")
                    with open(readme_file, 'r') as f:
                        lines = f.readlines()[:10]  # First 10 lines
                        print(''.join(lines))
                        if len(lines) == 10:
                            print("... (truncated)")
                
                solution_file = sample_dir / "solution.cpp"
                if solution_file.exists():
                    print("\n--- solution.cpp ---")
                    with open(solution_file, 'r') as f:
                        lines = f.readlines()[:15]  # First 15 lines
                        print(''.join(lines))
                        if len(lines) == 15:
                            print("... (truncated)")
    else:
        print("💡 No solutions found yet. Run the downloader to get started!")
        print()
        
        response = input("Would you like to run the downloader now? (y/n): ").lower().strip()
        if response in ['y', 'yes']:
            print("\n🚀 Running downloader...")
            try:
                subprocess.run([sys.executable, "leetcode_downloader.py", "--output", "demo_output"], check=True)
                print("\n✅ Demo completed! Check the 'demo_output' folder.")
            except subprocess.CalledProcessError as e:
                print(f"\n❌ Error running downloader: {e}")
            except FileNotFoundError:
                print("\n❌ leetcode_downloader.py not found in current directory")
    
    print(f"\n📚 For more information, check the README.md file")
    print(f"🔗 Inspired by: https://github.com/Rage997/leetfetch")

if __name__ == "__main__":
    main()
