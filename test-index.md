# Markdown Test Files

This directory contains test files to demonstrate GitHub-flavored markdown rendering with Grip.

## Test Files

### [test-features.md](test-features.md)
Basic markdown features including:
- Headers and text formatting
- Lists (ordered, unordered, task lists)
- Links and code blocks
- Tables and blockquotes
- GitHub alerts

### [test-code.md](test-code.md)
Syntax highlighting examples for:
- Python
- JavaScript
- Bash/Shell
- JSON
- YAML
- Diff

### [test-advanced.md](test-advanced.md)
Advanced features including:
- Math expressions
- Footnotes
- Nested blockquotes
- Complex tables
- HTML details/summary
- Mermaid diagrams
- Keyboard keys

## Testing

To preview these files with Grip:

```bash
# Preview specific file
grip test-features.md

# Preview this index (default port 6419)
grip test-index.md

# Use custom port
grip test-code.md 8080
```

Then open your browser to the displayed URL (typically `http://localhost:6419`).
