# ShelfLife: The Command Line Pantry Manager

ShelfLife is a CLI tool designed to help users track grocery expiration dates and prevent food waste. Users can add items with specific purchase and expiry dates, view a color-coded dashboard of expiring goods, and receive notifications for items that need to be used within 48 hours. The tool stores data in a simple JSON flat file, making it lightweight and portable. It features commands to log inventory, remove consumed items, and generate a quick report on what should be cooked next. It is perfect for managing kitchen inventory without the bloat of graphical calorie trackers or complex database management systems.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd shelflife:-the-command-line-pantry-manager
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start ShelfLife: The Command Line Pantry Manager.

## Project Structure

```
├── cli.py
├── inventory.py
├── storage.py
├── notifications.py
├── formatter.py
├── requirements.txt
└── README.md
```

## Modules

- **entry_point**: Core module for entry_point functionality.
- **core**: Core module for core functionality.
- **persistence**: Core module for persistence functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
