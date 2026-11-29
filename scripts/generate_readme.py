
from pathlib import Path
import re
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"

TRACKS = {
    "Automation": "AUTOMATION",
    "Software": "SOFTWARE",
    "Robotics": "ROBOTICS",
    "AI & Data": "AI-DATA",
    "Embedded Systems": "EMBEDDED",
    "Cross-Disciplinary": "CROSS-DISCIPLINARY",
}


def get_display_name(directory: Path) -> str:
    """Use the first Markdown heading as the display name."""
    readme = directory / "README.md"

    if readme.exists():
        content = readme.read_text(encoding="utf-8")

        for line in content.splitlines():
            match = re.match(r"^#\s+(.+?)\s*#*\s*$", line)
            if match:
                return match.group(1).strip()

    return directory.name


def make_link(directory: Path) -> str:
    """Create a repository-relative Markdown link."""
    relative_path = directory.relative_to(ROOT).as_posix()
    url = quote(relative_path, safe="/")

    return f"[{get_display_name(directory)}]({url}/)"


def discover_directories(parent: Path) -> list[Path]:
    """Return immediate subdirectories containing README.md."""
    if not parent.is_dir():
        return []

    return sorted(
        (
            directory
            for directory in parent.iterdir()
            if directory.is_dir()
            and (directory / "README.md").is_file()
        ),
        key=lambda path: path.name.lower(),
    )



from pathlib import Path
import re
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
README_PATH = ROOT / "README.md"

TRACKS = {
    "Automation": "AUTOMATION",
    "Software": "SOFTWARE",
    "Robotics": "ROBOTICS",
    "AI & Data": "AI-DATA",
    "Embedded Systems": "EMBEDDED",
    "Cross-Disciplinary": "CROSS-DISCIPLINARY",
}


def get_display_name(directory: Path) -> str:
    """Use the first Markdown heading as the display name."""
    readme = directory / "README.md"

    if readme.exists():
        content = readme.read_text(encoding="utf-8")

        for line in content.splitlines():
            match = re.match(r"^#\s+(.+?)\s*#*\s*$", line)
            if match:
                return match.group(1).strip()

    return directory.name


def make_link(directory: Path) -> str:
    """Create a repository-relative Markdown link."""
    relative_path = directory.relative_to(ROOT).as_posix()
    url = quote(relative_path, safe="/")

    return f"[{get_display_name(directory)}]({url}/)"


def discover_directories(parent: Path) -> list[Path]:
    """Return immediate subdirectories containing README.md."""
    if not parent.is_dir():
        return []

    return sorted(
        (
            directory
            for directory in parent.iterdir()
            if directory.is_dir()
            and (directory / "README.md").is_file()
        ),
        key=lambda path: path.name.lower(),
    )



def generate_projects(track_path: Path) -> str:
    projects_path = track_path / "Projects"
    projects = discover_directories(projects_path)

    return "\n".join(
        f"- {make_link(project)}"
        for project in projects
    )


def generate_knowledge(track_path: Path) -> str:
    knowledge_path = track_path / "Knowledge Hub"
    hubs = discover_directories(knowledge_path)

    lines = []

    for hub in hubs:
        lines.append(f"- {make_link(hub)}")

        guides = discover_directories(hub)

        for guide in guides:
            lines.append(f"  - {make_link(guide)}")

    return "\n".join(lines)



def replace_generated_section(
    content: str,
    section_id: str,
    generated_content: str,
) -> str:
    start_marker = (
        f"<!-- AUTO-GENERATED: {section_id}:START -->"
    )
    end_marker = (
        f"<!-- AUTO-GENERATED: {section_id}:END -->"
    )

    pattern = re.compile(
        re.escape(start_marker)
        + r".*?"
        + re.escape(end_marker),
        re.DOTALL,
    )

    replacement = (
        f"{start_marker}\n"
        f"{generated_content}\n"
        f"{end_marker}"
    )

    updated, count = pattern.subn(replacement, content)

    if count != 1:
        raise ValueError(
            f"Expected exactly one marker pair for "
            f"{section_id}; found {count}."
        )

    return updated


def main():
    content = README_PATH.read_text(encoding="utf-8")

    for track_name, marker_prefix in TRACKS.items():
        track_path = ROOT / track_name

        projects = generate_projects(track_path)
        knowledge = generate_knowledge(track_path)

        content = replace_generated_section(
            content,
            f"{marker_prefix}-PROJECTS",
            projects,
        )

        content = replace_generated_section(
            content,
            f"{marker_prefix}-KNOWLEDGE",
            knowledge,
        )

    README_PATH.write_text(content, encoding="utf-8")
    print("Main README updated successfully.")


if __name__ == "__main__":
    main()



def replace_generated_section(
    content: str,
    section_id: str,
    generated_content: str,
) -> str:
    start_marker = (
        f"<!-- AUTO-GENERATED: {section_id}:START -->"
    )
    end_marker = (
        f"<!-- AUTO-GENERATED: {section_id}:END -->"
    )

    pattern = re.compile(
        re.escape(start_marker)
        + r".*?"
        + re.escape(end_marker),
        re.DOTALL,
    )

    replacement = (
        f"{start_marker}\n"
        f"{generated_content}\n"
        f"{end_marker}"
    )

    updated, count = pattern.subn(replacement, content)

    if count != 1:
        raise ValueError(
            f"Expected exactly one marker pair for "
            f"{section_id}; found {count}."
        )

    return updated


def main():
    content = README_PATH.read_text(encoding="utf-8")

    for track_name, marker_prefix in TRACKS.items():
        track_path = ROOT / track_name

        projects = generate_projects(track_path)
        knowledge = generate_knowledge(track_path)

        content = replace_generated_section(
            content,
            f"{marker_prefix}-PROJECTS",
            projects,
        )

        content = replace_generated_section(
            content,
            f"{marker_prefix}-KNOWLEDGE",
            knowledge,
        )

    README_PATH.write_text(content, encoding="utf-8")
    print("Main README updated successfully.")


if __name__ == "__main__":
    main()
