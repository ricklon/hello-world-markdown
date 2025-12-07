# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple markdown documentation project that uses [Grip](https://github.com/joeyespo/grip) to render GitHub Flavored Markdown locally.

## Development Commands

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Preview Markdown
```bash
grip
```
Opens a local server at `http://localhost:6419` to view rendered markdown files.

By default, Grip previews [README.md](README.md) in the current directory.

## Git Workflow

This project uses feature branches to track new features and is managed with git and GitHub.

### Branch Strategy

- `main` - Primary branch for stable content
- Feature branches - Created for each new feature or change

### Creating a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### Standard Workflow

```bash
# Make changes to files
git add .
git commit -m "Description of changes"
git push -u origin feature/your-feature-name
```

Then create a pull request on GitHub to merge the feature branch into `main`.
