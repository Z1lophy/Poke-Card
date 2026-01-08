# Contributing to Poke Cards Bot

Thank you for your interest in contributing to Poke Cards!

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue on GitHub with:
- Description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Bot version/Python version

### Adding Features

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Test thoroughly
5. Commit: `git commit -m "Add amazing feature"`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

### Adding New Pokemon

To add new Pokemon cards:

1. Edit `utils/pokemon_generator.py`
2. Add Pokemon data to `POKEMON_DATABASE`
3. Run `python scripts/generate_all_pokemon.py`
4. Test the new cards work correctly
5. Submit a PR

### Code Style

- Follow PEP 8 Python style guide
- Use type hints where possible
- Add docstrings to functions/classes
- Keep functions focused and small

### Testing

Before submitting:
- Test all commands work
- Verify pack opening works correctly
- Check that user data saves properly
- Ensure no errors in console

## Questions?

Open an issue or contact the maintainers!
