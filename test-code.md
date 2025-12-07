# Code Examples

This file showcases syntax highlighting for various programming languages.

## Python

```python
class Calculator:
    """A simple calculator class."""

    def __init__(self):
        self.result = 0

    def add(self, x, y):
        """Add two numbers."""
        self.result = x + y
        return self.result

    def multiply(self, x, y):
        """Multiply two numbers."""
        self.result = x * y
        return self.result

# Usage
calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 2))
```

## JavaScript

```javascript
// ES6+ Features
const greet = (name) => {
    return `Hello, ${name}!`;
};

class Person {
    constructor(name, age) {
        this.name = name;
        this.age = age;
    }

    introduce() {
        console.log(`I'm ${this.name}, ${this.age} years old.`);
    }
}

const person = new Person('Alice', 30);
person.introduce();
```

## Bash/Shell

```bash
#!/bin/bash

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Install dependencies
if command_exists pip; then
    pip install -r requirements.txt
    echo "Dependencies installed successfully!"
else
    echo "Error: pip is not installed"
    exit 1
fi
```

## JSON

```json
{
    "name": "hello-world-markdown",
    "version": "1.0.0",
    "description": "A simple markdown project",
    "repository": {
        "type": "git",
        "url": "https://github.com/ricklon/hello-world-markdown"
    },
    "dependencies": {
        "grip": "latest"
    }
}
```

## YAML

```yaml
name: CI Pipeline
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: echo "Running tests..."
```

## Diff

```diff
- Old line that was removed
+ New line that was added
  Unchanged line
```
