"""Check visible Markdown against independent, literal profile expectations."""

import layout


def sections(text):
    """Preserve duplicates so an ambiguous section cannot satisfy a check."""
    result = {}
    body = []
    for _, _, line, cuts in layout._active_lines(text):
        heading = layout._heading(line, cuts)
        if heading and heading[0] <= 2:
            body = []
            if heading[0] == 2:
                result.setdefault(heading[1], []).append(body)
        elif line.strip():
            body.append(line)
    return result


def phrases(values):
    """Return the profile's phrases, or raise ValueError unless they are a nonempty list of nonblank text."""
    if not isinstance(values, list) or not values or any(
            not isinstance(v, str) or not v.strip() for v in values):
        raise ValueError("expected a nonempty list of phrases")
    return values


def unique(groups, name):
    """Return the lines of the only section with this name, or raise ValueError."""
    if len(groups.get(name, [])) != 1:
        raise ValueError("missing or ambiguous root section: " + name)
    return groups[name][0]


def active(text):
    """Return the visible text on one line, so that wrapping cannot hide a phrase."""
    return " ".join(" ".join(line.split()) for _, _, line, _ in layout._active_lines(text))


def check_sections(files, profile, routes):
    """Raise ValueError unless the root and topic files hold what the profile's section fields expect.

    routes maps each topic to its file. The guidance tests guide describes the fields.
    """
    root = files["AGENTS.md"]
    groups = sections(root)
    for key in ("sections", "triggers", "scoped"):
        if not isinstance(profile.get(key, {}), dict):
            raise ValueError("expected a mapping for " + key)
    for heading, expected in profile.get("sections", {}).items():
        body = " ".join(" ".join(unique(groups, heading)).split())
        for phrase in phrases(expected):
            if phrase not in body:
                raise ValueError("missing root safeguard in " + heading + ": " + phrase)
    if "absent_headings" in profile:
        for heading in phrases(profile["absent_headings"]):
            if heading in groups:
                raise ValueError("unexpected root section: " + heading)
    for topic, expected in profile.get("triggers", {}).items():
        lines = unique(groups, "File-specific guidance")
        matches = [line for line in lines if (routes[topic], False) in
                   layout._read_targets("## File-specific guidance\n" + line)]
        if len(matches) != 1 or not all(p in matches[0] for p in phrases(expected)):
            raise ValueError("missing or ambiguous read trigger: " + topic)
    if profile.get("scoped"):
        routine = (active(root), active(files[layout.CORE]))
        for topic, expected in profile["scoped"].items():
            owner = active(files[routes[topic]])
            for phrase in phrases(expected):
                if phrase not in owner or any(phrase in body for body in routine):
                    raise ValueError("missing or misplaced scoped detail: " + topic + ": " + phrase)
