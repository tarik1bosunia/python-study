# Python Study Project

A collection of Python learning exercises covering fundamental concepts including modules, object-oriented programming, and bioinformatics with BioPython.

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [Modules Description](#modules-description)
- [Usage Examples](#usage-examples)
- [Requirements](#requirements)
- [Learning Topics](#learning-topics)

## 🎯 Overview

This repository contains various Python scripts demonstrating core programming concepts:
- Module imports and package structure
- Object-oriented programming (OOP) with classes
- Working with BioPython for GenBank file parsing
- Custom math utility libraries

## 📁 Project Structure

```
python-study/
├── main.py                  # Module import demonstrations
├── mathlib.py              # Math utility functions (root level)
├── oop.py                  # OOP examples (Dog, BankAccount classes)
├── genbank_file_read.py    # BioPython GenBank parser
├── README.md               # Project documentation
├── data/
│   └── is_orchid.gbk      # Sample GenBank data file
└── lib/
    ├── __init__.py        # Package initializer
    └── mathlib.py         # Math utility functions (package level)
```

## 🚀 Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install biopython
```

### 4. Deactivate When Done

```bash
deactivate
```

## 📚 Modules Description

### `main.py`
Demonstrates different import methods:
- Direct module import
- Selective function imports (`from module import function`)
- Package imports with custom structure

### `mathlib.py` & `lib/mathlib.py`
Simple math utility modules containing:
- `add(a, b)` - Addition function
- `subtract(a, b)` - Subtraction function

### `oop.py`
Object-oriented programming examples:
- **Dog Class**: Demonstrates class attributes, instance attributes, and methods
- **Counter Class**: Shows instance-specific state management
- **BankAccount Class**: Illustrates encapsulation with public, protected, and private attributes

### `genbank_file_read.py`
BioPython implementation for parsing GenBank files:
- Reads GenBank format files
- Extracts sequence records
- Displays sequence ID, representation, and length

## 💻 Usage Examples

### Running the Main Module

```bash
python main.py
```

Expected output:
```
add= 5
subtract= 3
```

### Running OOP Examples

Uncomment the desired section in `oop.py` and run:
```bash
python oop.py
```

### Parsing GenBank Files

```bash
python genbank_file_read.py
```

## 📦 Requirements

- Python 3.6+
- BioPython

Install all dependencies:
```bash
pip install -r requirements.txt
```

*(Note: Create a `requirements.txt` file with `biopython` listed)*

## 🎓 Learning Topics

This project covers:

1. **Module System**
   - Importing modules and packages
   - Creating custom packages with `__init__.py`
   - Different import syntaxes

2. **Object-Oriented Programming**
   - Class and instance attributes
   - Methods and constructors (`__init__`)
   - Encapsulation (public, protected, private)
   - The `self` parameter

3. **BioPython**
   - SeqIO module for sequence parsing
   - Working with GenBank format files
   - Biological sequence manipulation

4. **Virtual Environments**
   - Isolating project dependencies
   - Managing Python packages

## 📝 Notes

- The project contains commented-out code sections for learning purposes
- Uncomment sections to test different implementations
- GenBank file path in `genbank_file_read.py` may need adjustment

## 🤝 Contributing

This is a personal learning project. Feel free to fork and experiment!

## 📄 License

This project is for educational purposes.