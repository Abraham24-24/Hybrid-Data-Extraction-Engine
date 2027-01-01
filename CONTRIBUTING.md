\# Contributing to Hybrid Data Extraction Engine



Thank you for your interest in contributing to this project.



Contributions that improve functionality, reliability, documentation, accessibility and responsible data extraction are welcome.



\## Ways to Contribute



\- Report bugs.

\- Suggest new features.

\- Improve documentation.

\- Improve extraction adapters.

\- Develop automated tests.

\- Improve data validation and error handling.

\- Identify performance and reliability improvements.



\## Development Setup



1\. Fork the repository.

2\. Clone your fork.

3\. Create a Python virtual environment.

4\. Install dependencies from requirements.txt.

5\. Create a branch for your changes.



Example branch command:



&#x20;   git checkout -b feature/your-feature-name



\## Reporting Bugs



Include the following information:



\- A clear description of the problem.

\- Steps to reproduce the issue.

\- Expected and actual behaviour.

\- Python version and operating system.

\- Relevant error messages or logs.



Do not include passwords, API keys or sensitive information.



\## Code Guidelines



\- Follow Python PEP 8 conventions.

\- Use descriptive variable and function names.

\- Keep modules focused and maintainable.

\- Handle errors appropriately.

\- Avoid unnecessary dependencies.

\- Document new functionality.

\- Respect website access policies and request limits.



\## Testing Changes



Check dependency compatibility:



&#x20;   python -m pip check



For changes affecting the extraction pipeline, run:



&#x20;   python run.py --skip-selenium



If your changes affect browser-based extraction, also test:



&#x20;   python run.py



Automated regression tests are planned.



\## Submitting a Pull Request



1\. Commit your changes using descriptive commit messages.

2\. Push your development branch.

3\. Open a pull request against the main branch.

4\. Explain the purpose of the changes.

5\. Include relevant test results.

6\. Respond to review feedback.



\## Responsible Contributions



Do not introduce functionality designed to bypass access controls, collect unauthorized private information or violate website terms of service.



\## License



By submitting a contribution, you agree that your contribution may be distributed under the project's MIT License.



\## Maintainer



Abraham Adeboye



GitHub: https://github.com/Abraham24-24

