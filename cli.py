import typer
import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from typing import Optional
from enum import Enum

app = typer.Typer(
    name="github-trending",
    help="A CLI tool to browse GitHub trending repositories",
    no_args_is_help=False
)
console = Console()


class TimeRange(str, Enum):
    daily = "daily"
    weekly = "weekly"
    monthly = "monthly"


def fetch_trending_repos(language: Optional[str] = None, since: str = "daily") -> list[dict]:
    """Fetch trending repositories from GitHub."""
    base_url = "https://github.com/trending"

    # Build URL with optional language
    if language:
        url = f"{base_url}/{language}"
    else:
        url = base_url

    # Add time range parameter
    params = {"since": since}

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        console.print(f"[bold red]Error fetching data:[/bold red] {e}")
        raise typer.Exit(1)

    soup = BeautifulSoup(response.text, "html.parser")
    repos = []

    # Find all repository articles
    repo_articles = soup.find_all("article", class_="Box-row")

    for article in repo_articles:
        repo_data = {}

        # Get repository name and owner
        h2_tag = article.find("h2")
        if h2_tag:
            a_tag = h2_tag.find("a")
            if a_tag:
                full_name = a_tag.get("href", "").strip("/")
                parts = full_name.split("/")
                if len(parts) >= 2:
                    repo_data["owner"] = parts[0]
                    repo_data["name"] = parts[1]
                    repo_data["full_name"] = full_name
                    repo_data["url"] = f"https://github.com/{full_name}"

        # Get description
        p_tag = article.find("p", class_="col-9")
        repo_data["description"] = p_tag.get_text(strip=True) if p_tag else "No description"

        # Get programming language
        lang_span = article.find("span", itemprop="programmingLanguage")
        repo_data["language"] = lang_span.get_text(strip=True) if lang_span else "Unknown"

        # Get stars count
        stars_link = article.find("a", href=lambda x: x and "/stargazers" in x)
        repo_data["stars"] = stars_link.get_text(strip=True).replace(",", "") if stars_link else "0"

        # Get forks count
        forks_link = article.find("a", href=lambda x: x and "/forks" in x)
        repo_data["forks"] = forks_link.get_text(strip=True).replace(",", "") if forks_link else "0"

        # Get stars today/this week/this month
        stars_today_span = article.find("span", class_="d-inline-block float-sm-right")
        repo_data["stars_period"] = stars_today_span.get_text(strip=True) if stars_today_span else ""

        if repo_data.get("full_name"):
            repos.append(repo_data)

    return repos


def display_repos(repos: list[dict], time_range: str):
    """Display repositories in a beautiful table."""
    if not repos:
        console.print("[yellow]No trending repositories found.[/yellow]")
        return

    # Create header
    time_labels = {
        "daily": "today",
        "weekly": "this week",
        "monthly": "this month"
    }

    console.print()
    console.print(
        Panel(
            f"[bold cyan]GitHub Trending Repositories[/bold cyan]\n"
            f"[dim]Showing top {len(repos)} repositories {time_labels.get(time_range, time_range)}[/dim]",
            expand=False
        )
    )
    console.print()

    # Create table
    table = Table(show_header=True, header_style="bold magenta", expand=True)
    table.add_column("#", style="dim", width=4)
    table.add_column("Repository", style="cyan", min_width=25)
    table.add_column("Description", style="white", max_width=50)
    table.add_column("Language", style="yellow", justify="center")
    table.add_column("⭐ Stars", style="green", justify="right")
    table.add_column("🍴 Forks", style="blue", justify="right")
    table.add_column("📈 Period", style="magenta", justify="right")

    for idx, repo in enumerate(repos, 1):
        # Truncate description if too long
        desc = repo.get("description", "No description")
        if len(desc) > 47:
            desc = desc[:47] + "..."

        table.add_row(
            str(idx),
            f"[link={repo.get('url', '')}]{repo.get('full_name', 'Unknown')}[/link]",
            desc,
            repo.get("language", "Unknown"),
            repo.get("stars", "0"),
            repo.get("forks", "0"),
            repo.get("stars_period", "")
        )

    console.print(table)
    console.print()


@app.command()
def main(
    language: Optional[str] = typer.Option(
        None,
        "--language", "-l",
        help="Filter by programming language (e.g., python, javascript, rust)"
    ),
    since: TimeRange = typer.Option(
        TimeRange.daily,
        "--since", "-s",
        help="Time range for trending: daily, weekly, or monthly"
    ),
    limit: int = typer.Option(
        25,
        "--limit", "-n",
        help="Maximum number of repositories to display (max 25)"
    )
):
    """
    Browse GitHub Trending Repositories from your terminal.

    Fetches and displays the most popular repositories on GitHub
    based on the specified time range and optional language filter.

    Examples:

        main                     # Show daily trending repos

        main -l python           # Show Python trending repos

        main -s weekly -l rust   # Weekly trending Rust repos

        main -s monthly -n 10    # Top 10 monthly trending repos
    """
    with console.status("[bold green]Fetching trending repositories...[/bold green]"):
        repos = fetch_trending_repos(language=language, since=since.value)

    # Limit the results
    limit = min(limit, 25)
    repos = repos[:limit]

    display_repos(repos, since.value)


@app.command()
def languages():
    """
    Show a list of popular programming languages you can filter by.
    """
    popular_languages = [
        "python", "javascript", "typescript", "java", "go", "rust", "c++", "c",
        "ruby", "php", "swift", "kotlin", "scala", "r", "shell", "vue", "dart",
        "elixir", "clojure", "haskell", "lua", "perl", "julia", "c#"
    ]

    console.print()
    console.print(Panel("[bold cyan]Popular Programming Languages[/bold cyan]", expand=False))
    console.print()

    table = Table(show_header=False, box=None, padding=(0, 2))

    # Display in 4 columns
    cols = 4
    for i in range(0, len(popular_languages), cols):
        row = popular_languages[i:i + cols]
        while len(row) < cols:
            row.append("")
        table.add_row(*[f"[yellow]• {lang}[/yellow]" if lang else "" for lang in row])

    console.print(table)
    console.print()
    console.print("[dim]Usage: github-trending -l <language>[/dim]")
    console.print()


if __name__ == "__main__":
    app()
