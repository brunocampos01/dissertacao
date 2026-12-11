# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex and others) working in this repository.

## Project

Master's dissertation workspace: ROS2 study notes, federated learning notes and a
small ROS2 Python package used to learn `rclpy`.

## Layout

- `README.md` – ROS2 concepts and command cheat sheet.
- `federated_learning.md` – federated learning notes.
- `references/images/` – images used by the README.
- `src/ros2_tests/my_py_pkg/` – ROS2 `ament_python` package (`py_node` entry point).

## Build and test

Requires ROS2 Jazzy. CI runs the same steps (`.github/workflows/ros2-ci.yml`).

```bash
source /opt/ros/jazzy/setup.bash
colcon build --packages-select my_py_pkg
colcon test --packages-select my_py_pkg && colcon test-result --verbose
```

## Rules

- Do not commit PDFs or other reference papers (`*.pdf` is git-ignored); they are
  large and copyrighted.
- Every Python file needs the MIT copyright header (checked by `ament_copyright`).
- Code style: flake8 (max line 99, single quotes) and pep257, enforced by `colcon test`.
- Commit messages follow Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`).
