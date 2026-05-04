"""Utilities for reading and formatting simple 3SAT instances."""


def parse_3sat_file(file_path):
    """Parse a 3SAT txt file where each non-empty line has exactly 3 literals."""
    clauses = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            stripped = line.strip()
            if not stripped:
                continue

            literals = stripped.split()
            if len(literals) != 3:
                raise ValueError(
                    f"{file_path}:{line_number} must contain exactly 3 literals, "
                    f"got {len(literals)}."
                )

            clauses.append(literals)

    if not clauses:
        raise ValueError(f"{file_path} does not contain any clauses.")

    return clauses


def literal_to_display(literal):
    """Convert a literal such as '-x' to a display form such as '¬x'."""
    if literal.startswith("-"):
        return f"¬{literal[1:]}"
    return literal


def formula_to_string(clauses):
    """Format clauses as a compact 3SAT formula string."""
    clause_strings = []
    for clause in clauses:
        displayed_literals = [literal_to_display(literal) for literal in clause]
        clause_strings.append("(" + " ∨ ".join(displayed_literals) + ")")
    return " ∧ ".join(clause_strings)
