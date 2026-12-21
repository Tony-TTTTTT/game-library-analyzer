# Game Library Analyzer

A beginner-friendly Python project built with `pandas` to analyze a personal game library CSV dataset through an interactive command-line menu.

## Features

* **Interactive CLI Menu:** Prompts the user to choose from 9 different library reports with input validation.
* **Overall Library Stats:** Calculates the total number of games, total money spent, and total hours played across the entire library.
* **Backlog Analysis:** Filters games with `0` hours played to list unplayed titles, count them, and calculate the total money sitting unplayed.
* **Dataset Preview:** Displays the first 5 rows of the dataset for quick inspection.
* **Value-Per-Hour Rankings:** Filters played games (`hours_played > 0`), calculates `cost_per_hour`, and ranks the top 3 best-value and worst-value titles.

## Project Structure

```text
game-library-analyzer/
├── analyzer.py          # Main Python script with interactive menu
├── games.csv            # Sample dataset of games, prices, hours played, and ratings
├── pandas_cheatsheet.md # Personal quick-reference notes for pandas
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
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

## Example Usage

```text
Choose what you want to get a report
 1. Total number of games
 2. Total money spent across all games
 3. Total hours played across all games
 4. List of unplayed game titles
 5. Games are unplayed
 6. Total money sitting unplayed
 7. First 5 rows of the table
 8. Top 3 best-value games
 9. Top 3 worst-value games
 Input: 8

=== Top 3 best-value games ===
2    Stardew Valley
7          Factorio
1    Euro Truck Simulator 2
Name: title, dtype: object
```

