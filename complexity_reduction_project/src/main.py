from pathlib import Path

from graph_drawer import draw_reduction_graph
from reductions import build_reduction_graph
from sat_parser import parse_3sat_file


def run_reduction(input_file, problem_type, parameter_name, output_file):
    clauses = parse_3sat_file(input_file)
    m = len(clauses)

    if problem_type == "vertex_cover":
        parameter_value = 2 * m
    elif problem_type == "independent_set":
        parameter_value = m
    else:
        raise ValueError(f"Unsupported problem type: {problem_type}")

    G, labels, clause_edges, complement_edges = build_reduction_graph(clauses)
    draw_reduction_graph(
        clauses=clauses,
        G=G,
        labels=labels,
        clause_edges=clause_edges,
        complement_edges=complement_edges,
        problem_type=problem_type,
        parameter_name=parameter_name,
        parameter_value=parameter_value,
        output_path=output_file,
    )
    print(f"Generated {output_file}")


def main():
    project_root = Path(__file__).resolve().parents[1]
    test_dir = project_root / "test"
    output_dir = project_root / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    tasks = [
        (
            "vertex_cover_slide.txt",
            "vertex_cover",
            "k",
            "vertex_cover_slide.png",
        ),
        (
            "vertex_cover_custom.txt",
            "vertex_cover",
            "k",
            "vertex_cover_custom.png",
        ),
        (
            "independent_set_slide.txt",
            "independent_set",
            "n",
            "independent_set_slide.png",
        ),
        (
            "independent_set_custom.txt",
            "independent_set",
            "n",
            "independent_set_custom.png",
        ),
    ]

    for input_name, problem_type, parameter_name, output_name in tasks:
        run_reduction(
            input_file=test_dir / input_name,
            problem_type=problem_type,
            parameter_name=parameter_name,
            output_file=output_dir / output_name,
        )


if __name__ == "__main__":
    main()
