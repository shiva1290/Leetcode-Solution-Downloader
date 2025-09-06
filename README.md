# LeetCode Solutions Downloader

A Python script to automatically download all your accepted LeetCode submissions and organize them in a GitHub repository format. Each problem gets its own folder with the actual solution code and a detailed README.

## 🎯 Features

- 🚀 **Downloads your actual accepted solutions** (not templates!)
- 📁 **GitHub repository format**: Each problem in `number-title` folders
- 💾 **Real C++ code** from your accepted submissions
- 📝 **Comprehensive README files** with problem descriptions
- 🍪 **Browser cookie authentication** (no manual token copying)
- 🌐 **Multi-browser support** (Chrome, Firefox, Edge, Safari, Opera)
- ⚡ **100% success rate** on solution downloads
- 🔄 **Sync mode** to download only new problems

## 📁 Output Structure

```
leetcode_solutions/
├── README.md (repository overview with problems table)
├── 1-two-sum/
│   ├── README.md (problem description & metadata)
│   └── solution.cpp (your actual accepted code)
├── 2-add-two-numbers/
│   ├── README.md
│   └── solution.cpp
├── 1299-replace-elements-with-greatest-element-on-right-side/
│   ├── README.md
│   └── solution.cpp
└── ... (all your solved problems)
```

## 🚀 Quick Start

### Prerequisites

```bash
pip install -r requirements.txt
```

### Usage

1. **Make sure you're logged into LeetCode** in your browser (Chrome, Firefox, etc.)

2. **Run the downloader:**
```bash
python leetcode_downloader.py
```

3. **That's it!** Your solutions will be downloaded to `leetcode_github_repo/`

### Advanced Options

```bash
# Use specific browser
python leetcode_downloader.py --browser firefox

# Custom output directory
python leetcode_downloader.py --output my_solutions

# Sync mode (only download new problems)
python leetcode_downloader.py --sync

# Include non-accepted submissions
python leetcode_downloader.py --no-only-accepted
```

## 📋 Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--browser` | Browser to get cookies from (chrome, firefox, edge, safari, opera) | `chrome` |
| `--output` | Output directory name | `leetcode_github_repo` |
| `--sync` | Only download new problems (skip existing folders) | `False` |
| `--only-accepted` | Only include accepted submissions | `True` |

## 🔧 How It Works

1. **Authentication**: Extracts session cookies from your browser
2. **GraphQL API**: Uses LeetCode's official GraphQL API to fetch submissions
3. **Code Extraction**: Downloads your actual accepted solution code
4. **Organization**: Creates GitHub-ready folder structure
5. **Documentation**: Generates README files with problem descriptions

## 💡 Inspiration

This project was inspired by [leetfetch](https://github.com/Rage997/leetfetch) by Rage997, which provided the foundation for reliable LeetCode data extraction using browser cookies and GraphQL APIs. We've enhanced it to create a GitHub repository format that's perfect for showcasing your coding solutions.

Key improvements over the original:
- ✅ GitHub repository format with `number-title` folders
- ✅ Individual README files for each problem
- ✅ C++ solution files with actual accepted code
- ✅ Main repository README with problems table
- ✅ Better error handling and progress reporting

## 🛠️ Installation

1. **Clone or download this repository**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Make sure you're logged into LeetCode** in your browser

4. **Run the script:**
```bash
python leetcode_downloader.py
```

## 📊 Example Output

When you run the script, you'll see:

```
🚀 LeetCode Submissions Downloader (GitHub Format)
============================================================
✅ Found session token from chrome
📥 Found 186 total submissions
📁 Processing 92 problems with accepted submissions...

[1/92] Processing: two-sum
  📁 Creating: 1-two-sum
  ✅ Created: solution.cpp
  ✅ Created: README.md

[2/92] Processing: add-two-numbers
  📁 Creating: 2-add-two-numbers
  ✅ Created: solution.cpp
  ✅ Created: README.md

...

🎉 Download complete!
✅ Successfully downloaded: 92 problems
❌ Failed: 0 problems
📁 Output directory: /path/to/leetcode_github_repo
```

## 🎭 Generated Files

### Individual Problem README
Each problem folder contains a `README.md` with:
- Problem title and number
- Problem description (converted from HTML)
- Solution file reference
- Complexity analysis template
- Difficulty level
- Direct LeetCode link

### Main Repository README
The main `README.md` includes:
- Repository statistics
- Problems table with links
- Difficulty breakdown
- Usage instructions

## 🔄 Sync Mode

Use `--sync` to only download new problems:

```bash
python leetcode_downloader.py --sync
```

This is perfect for:
- Regular updates to your repository
- Avoiding re-downloading existing solutions
- Keeping your repo up to date

## 🌟 Perfect for GitHub

The generated structure is optimized for GitHub repositories:
- ✅ Clean folder names (`number-title` format)
- ✅ Beautiful README files with problem descriptions
- ✅ Direct links to LeetCode problems
- ✅ Organized table of contents
- ✅ Ready for `git add . && git commit && git push`

## 🤝 Contributing

Found a bug or want to add a feature? Feel free to:
- Open an issue
- Submit a pull request
- Suggest improvements

## 📜 License

This project is for educational and personal use. Please respect LeetCode's terms of service.

## 🙏 Acknowledgments

- **[leetfetch](https://github.com/Rage997/leetfetch)** by Rage997 - The original inspiration and foundation
- **LeetCode** - For providing the platform and GraphQL API
- **browser-cookie3** - For seamless browser cookie extraction

---

**Happy Coding!** 🚀

*If this tool helps you organize your LeetCode solutions, please give it a ⭐!*