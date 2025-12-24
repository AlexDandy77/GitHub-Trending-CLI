# GitHub Trending CLI

A command-line interface tool to browse GitHub trending repositories directly from your terminal.

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Description

GitHub Trending CLI is a powerful command-line tool that scrapes GitHub's trending page and displays the most popular repositories in a beautiful, easy-to-read format. Filter by programming language and time range to discover the hottest projects on GitHub!

**Project based on:** [roadmap.sh/projects/github-trending-cli](https://roadmap.sh/projects/github-trending-cli)

## Features
- 🔍 **Browse Trending Repos** - View GitHub's trending repositories directly in your terminal
- 🌐 **Filter by Language** - Filter repositories by any programming language
- 📅 **Time Range** - Choose between daily, weekly, or monthly trending
- 🎨 **Beautiful Output** - Rich, colorful tables with clickable links
- ⚡ **Fast & Lightweight** - Quick responses with minimal dependencies

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd "GitHub Trending CLI"
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On macOS/Linux
.\venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Show today's trending repositories:
```bash
python cli.py main
```

### Filter by Language

Show trending Python repositories:
```bash
python cli.py main -l python
```

Show trending JavaScript repositories:
```bash
python cli.py main --language javascript
```

### Filter by Time Range

Show weekly trending repositories:
```bash
python cli.py main -s weekly
```

Show monthly trending repositories:
```bash
python cli.py main --since monthly
```

### Combine Filters

Show weekly trending Rust repositories:
```bash
python cli.py main -l rust -s weekly
```

### Limit Results

Show only top 10 repositories:
```bash
python cli.py main -n 10
```

### List Available Languages

Show popular programming languages you can filter by:
```bash
python cli.py languages
```

### Get Help

```bash
python cli.py --help
```

## 📋 Command Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--language` | `-l` | Filter by programming language | None (all languages) |
| `--since` | `-s` | Time range: daily, weekly, monthly | daily |
| `--limit` | `-n` | Maximum repositories to show (max 25) | 25 |
| `--help` | | Show help message | |

## 🛠️ Dependencies

- [Typer](https://typer.tiangolo.com/) - CLI framework
- [Rich](https://rich.readthedocs.io/) - Beautiful terminal formatting
- [Requests](https://requests.readthedocs.io/) - HTTP library
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) - HTML parsing

## 📸 Example Output

```
╭──────────────────────────────────────────────────╮
│ 🔥 GitHub Trending Repositories                  │
│ Showing top 25 repositories today                │
╰──────────────────────────────────────────────────╯

 #   Repository          Description              Language   ⭐ Stars  🍴 Forks  📈 Period
 1   user/awesome-repo   An awesome project...    Python     1,234    123       456 stars today
 2   org/cool-lib        A cool library for...    Rust       987      98        234 stars today
...
```

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.
