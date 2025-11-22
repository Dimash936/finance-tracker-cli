# Finance Tracker CLI
A simple command-line finance tracker built with Python + SQLite.
You can add transactions, categorize them, filter them, and remove them.

All data is stored in `finance.db`

## Installation
```bash
git clone git@github.com:CUB-Python-2025-Fall/lab02-Dimash936.git
cd lab02-Dimash936

uv venv
source .venv/bin/activate
uv sync
```
## Running the CLI
Run any comand like this
```bash
python -m src.main --help
```
Examples:
```bash
python -m src.main list
python -m src.main add income 100 2025-01-01 --note "Salary"
```

## Commands
### **Add transaction**
```
python -m src.main add <type> <amount> <date> [--note TEXT]
```
- `<type>` - `inconme` or `expense`
- `<amount>` - number
- `<date>` - date in format `YYYY-DD-MM`
- `--note/-n` - optional, note

### **Remove a transaction**
```
python -m src.main <id>
```
- `<id>` - Id of transaction to be removed
### List 
```
python -m src.main list
```
**Optional filters**
- `--after DATE` - show only transactions **after** this date
- `--before DATE` - show only transactions **before** this date
- `--type TYPE` - `income` or `expense`
- `--category NAME` - filter by category
  (can be used multiple times — transaction must contain **all** categories)

### Example communication
![alt text](img/example-transaction.png)
### Add category 
```
python -m src.main add-category <name>
```
### Remove category 
```
python -m src.main remove-category <name>
```
### List categories 
```
python -m src.main list-categories
```
### Tag category with transaction
```
python -m src.main <id> <name>
```
- `<id>` - id of transaction
- `<name>` - name of category 
### Example
![alt text](img/example2.png)
