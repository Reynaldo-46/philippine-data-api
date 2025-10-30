# Contributing to Philippine Data API Hub

Thank you for your interest in contributing to the Philippine Data API Hub! This guide will help you get started.

## 🤝 Ways to Contribute

- 🐛 **Report bugs** - Found an issue? Let us know!
- 💡 **Suggest features** - Have ideas for improvements?
- 📖 **Improve documentation** - Help make our docs better
- 🔧 **Submit code** - Fix bugs or add new features
- 📊 **Add data** - Help expand our datasets

## 🚀 Getting Started

### Development Setup

1. **Fork and clone the repository**
```bash
git clone https://github.com/your-username/philippine-data-api.git
cd philippine-data-api
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run tests to ensure everything works**
```bash
pytest
```

5. **Start the development server**
```bash
uvicorn app.main:app --reload
```

### Making Changes

1. **Create a new branch**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes**
   - Write clean, readable code
   - Follow existing code style
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes**
```bash
pytest
```

4. **Commit your changes**
```bash
git add .
git commit -m "Add: brief description of your changes"
```

## 📋 Pull Request Guidelines

### Before Submitting

- ✅ Ensure all tests pass
- ✅ Add tests for new features
- ✅ Update documentation if needed
- ✅ Check code follows project style
- ✅ Ensure no breaking changes (or document them)

### PR Description Template

```markdown
## Description
Brief description of what this PR does.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes

## Screenshots (if applicable)

## Additional Notes
Any additional information that would be helpful for reviewers.
```

## 🎯 Development Guidelines

### Code Style

- **Python**: Follow PEP 8 guidelines
- **Type Hints**: Use type hints for function parameters and return values
- **Docstrings**: Add docstrings to all public functions
- **Variable Names**: Use descriptive names

Example:
```python
async def get_provinces_by_region(region_code: str) -> List[Dict[str, Any]]:
    """
    Retrieve all provinces within a specific region.
    
    Args:
        region_code: The region code to filter by
        
    Returns:
        List of province dictionaries
        
    Raises:
        HTTPException: If region not found or data unavailable
    """
```

### Testing

- Write tests for all new features
- Aim for high test coverage
- Use descriptive test names
- Test both success and error cases

```python
def test_get_provinces_by_region_success():
    """Test successful retrieval of provinces by region"""
    
def test_get_provinces_by_region_not_found():
    """Test handling of non-existent region code"""
```

### API Design

- Follow RESTful conventions
- Use consistent response formatting
- Include proper error handling
- Add appropriate HTTP status codes
- Document all endpoints

## 📊 Data Contributions

### Adding New Data

1. **Follow existing JSON structure**
2. **Validate data accuracy** - Cross-reference with official sources
3. **Use consistent formatting** - Follow naming conventions
4. **Test with sample requests** - Ensure API works correctly

### Data Sources

When adding data, please reference official sources:
- Philippine Statistics Authority (PSA)
- Department of the Interior and Local Government (DILG)
- Commission on Elections (COMELEC)
- Other government agencies

## 🐛 Reporting Issues

### Bug Reports

Include the following information:

- **Description**: Clear description of the bug
- **Steps to Reproduce**: Step-by-step instructions
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: OS, Python version, etc.
- **Screenshots**: If applicable

### Feature Requests

Include the following information:

- **Feature Description**: Clear description of the feature
- **Use Case**: Why this feature would be useful
- **Proposed Solution**: How you think it could be implemented
- **Alternatives**: Other solutions you've considered

## 🔄 Review Process

1. **Automated Checks**: All PRs run automated tests
2. **Code Review**: Maintainers will review your code
3. **Feedback**: Address any requested changes
4. **Approval**: Once approved, your PR will be merged

### Review Criteria

- Code quality and style
- Test coverage
- Documentation completeness
- Breaking change considerations
- Performance implications

## 🎉 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes for significant contributions
- GitHub contributor graphs

## 📞 Getting Help

- **Questions**: Open a GitHub Discussion
- **Chat**: Join our Discord server (link in README)
- **Email**: Contact maintainers directly

## 📋 Development Tasks

### Good First Issues

Look for issues labeled `good first issue`:
- Documentation improvements
- Adding missing test cases
- Small bug fixes
- Data validation improvements

### Priority Areas

- **Data Expansion**: Adding more complete datasets
- **Performance**: Optimizing API response times
- **Testing**: Increasing test coverage
- **Documentation**: Improving API documentation

## 🛠️ Tools and Resources

### Recommended Tools

- **IDE**: VS Code with Python extension
- **API Testing**: Postman or Thunder Client
- **Database**: pgAdmin (for future PostgreSQL integration)

### Useful Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Python PEP 8 Style Guide](https://pep8.org/)

Thank you for contributing to the Philippine Data API Hub! 🇵🇭