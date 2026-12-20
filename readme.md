# Game Library Backlog Analyzer

A beginner-friendly Python project built with `pandas` to analyze a personal game library CSV dataset, calculate overall library statistics, identify unplayed games in the backlog, and track played vs. unplayed titles.

## Features

* **Data Loading:** Reads game library records (`title`, `genre`, `price`, `hours_played`, `rating`) from a CSV file using `pandas`.
* **Overall Library Stats:** Calculates the total number of games, total money spent, and total hours played across the entire library.
* **Backlog Analysis:** Filters games with `0` hours played to list unplayed titles, count them, and calculate the total money sitting unplayed.
* **Played Games Filtering:** Separates played games (`hours_played > 0`) into a clean DataFrame copy to prepare for value-per-hour analysis.

## Project Structure

```text
game-library-analyzer/
├── analyzer.py        # Main Python script for analyzing the game library
├── games.csv          # Sample dataset of games, prices, hours played, and ratings
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
```

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Tony-TTTTTT/game-library-analyzer.git
cd game-library-analyzer
```

### 2. Install dependencies
Make sure you have Python installed, then install `pandas`:
```bash
pip install -r requirements.txt
```

### 3. Run the analyzer
```bash
python analyzer.py
```

## Example Output

```text
=== Total number of games ===
10
=== Total money spent across all games ===
$274.91
=== Total hours played across all games ===
506
=== list of unplayed game titles ===
4    Transport Fever 2
6        Hollow Knight
Name: title, dtype: object
=== games are unplayed ===
2
=== Total money sitting unplayed ===
$54.98
=== Test ===
8
```

## Future Improvements

* Calculate cost-per-hour (`price / hours_played`) for played games to find the top 3 best-value and worst-value titles.
* Group statistics by `genre` to compare total games, total hours played, and average ratings, and export the summary to `genre_summary.csv`.