# Game Library Backlog Analyzer

A simple beginner Python project built with `pandas` to analyze a personal game library CSV dataset, identify unplayed games in the backlog, and calculate the total money sitting unplayed.

## Features

* **Data Loading:** Reads game library records (`title`, `genre`, `price`, `hours_played`, `rating`) from a CSV file using `pandas`.
* **Backlog Filtering:** Filters games with `0` hours played to separate the unplayed backlog from played titles.
* **Backlog Summary:** Outputs the unplayed game titles, total count of unplayed games, and total cost of unplayed games.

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
git clone https://github.com/your-username/game-library-analyzer.git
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
=== List of unplayed game titles ===
4    Transport Fever 2
6        Hollow Knight
Name: title, dtype: object
=== Number of unplayed games ===
2
=== Total money sitting unplayed ===
54.98
```

## Future Improvements

* Calculate cost-per-hour (`price / hours_played`) for played games to find the best-value titles.
* Group statistics by `genre` to compare total hours played and average ratings across categories.
