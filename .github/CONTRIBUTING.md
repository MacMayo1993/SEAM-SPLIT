# Contributing to Mayo Manifold Machine

Thank you for your interest in contributing to the Mayo Manifold Machine project!

## Ways to Contribute

### 1. Report Bugs

If you find a bug, please open an issue using the bug report template.

### 2. Suggest Features

Have an idea for a new feature? Open an issue using the feature request template.

### 3. Contribute Code

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`pytest`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### 4. Contribute Experimental Data

We actively seek experimental data to validate k*. See the experimental data
issue template for guidelines.

### 5. Improve Documentation

Documentation improvements are always welcome. This includes:
- Fixing typos
- Clarifying explanations
- Adding examples
- Translating content

## Development Setup

```bash
# Clone the repository
git clone https://github.com/macmayo/mayo-manifold-machine
cd mayo-manifold-machine

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where practical
- Write docstrings for all public functions
- Keep line length under 100 characters
- Use meaningful variable names

## Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for high test coverage
- Include both unit tests and integration tests

## Commit Messages

- Use clear, descriptive commit messages
- Start with a verb (Add, Fix, Update, Remove)
- Reference issues where applicable

## Pull Request Process

1. Update documentation if needed
2. Add tests for new functionality
3. Ensure all tests pass
4. Update CHANGELOG.md
5. Request review from maintainers

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow

## Questions?

Feel free to open an issue or contact Mac Mayo at macmarlins@gmail.com.

Thank you for contributing!
