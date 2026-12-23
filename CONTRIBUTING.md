# Suggest a quantum-inspired project

Open an issue with a public repository, the method name and a link to the relevant upstream documentation or paper. Explain which part of the classical computation uses the quantum-inspired method. Identify any connection you have to the project. Corrections and requests to remove misclassified work are welcome.

For a pull request, edit projects.json and use Python 3.11 or newer to update the table.

```sh
python3 check.py --write
python3 check.py
```

Reviewers check the implementation or method documentation against the inclusion criteria. A tool that simply accepts a QUBO, a generic classical heuristic or a hardware-only quantum application does not qualify on that basis. Avoid unsubstantiated performance comparisons. A listing implies neither a partnership nor a benchmark result.

Use public sources without personal contact details. Contributors retain authorship of their work and contribute under Apache-2.0. Use the [security policy](https://github.com/PQBlocks/.github/blob/main/SECURITY.md) for private security reports.
