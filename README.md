# Hello World

A simple markdown project with GitHub-flavored markdown preview support.

## Viewing with Grip

This project supports [Grip](https://github.com/joeyespo/grip) for rendering GitHub Flavored Markdown locally.

### Installation

```bash
pip install -r requirements.txt
```

### Usage

To preview the README locally:

```bash
grip
```

Then open your browser to `http://localhost:6419` to view the rendered markdown.

To preview a specific file:

```bash
grip test-features.md
```

## Process to Markdown Generator

Generate a markdown page with information about all running processes on your system.

### Running the Script

```bash
python process_to_markdown.py
```

This will create `PROCESSES.md` containing:

- A table of all running processes with PID, name, CPU%, memory%, and status
- System summary with CPU and memory information
- Processes sorted by memory usage

You can then preview the generated file with Grip:

```bash
grip PROCESSES.md
```

## Test Files

This repository includes test markdown files to demonstrate various GitHub-flavored markdown features:

- [test-index.md](test-index.md) - Index of all test files
- [test-features.md](test-features.md) - Basic markdown features
- [test-code.md](test-code.md) - Syntax highlighting examples
- [test-advanced.md](test-advanced.md) - Advanced markdown features
