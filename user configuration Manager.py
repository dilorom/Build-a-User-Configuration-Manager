# Create a dictionary for testing
test_settings = {
    "theme": "light",
    "language": "english",
    "notifications": "enabled"
}


def add_setting(settings, new_setting):
    """Add a new setting (key, value) to settings dict."""
    key = str(new_setting[0]).lower()
    value = str(new_setting[1]).lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"


def update_setting(settings, new_setting):
    """Update an existing setting's value."""
    key = str(new_setting[0]).lower()
    value = str(new_setting[1]).lower()

    if key in settings:
        settings.update({ key:value })
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings, key):
    """Delete a setting by key."""
    key_lower = str(key).lower()

    if key_lower in settings:
        del settings[key_lower]
        return f"Setting '{key_lower}' deleted successfully!"
    return "Setting not found!"


def view_settings(settings):
    """
    Return a formatted string of current settings.
    - If empty: "No settings available.\n"
    - Otherwise: list settings, capitalized keys, each setting on its own line, final newline.
    """
    if not settings:
        return "No settings available.\n"

    lines = ["Current User Settings:"]
    for key, value in settings.items():
        # Capitalize the first letter of each key; show value in its current form
        lines.append(f"{key.capitalize()}: {value}")
    return "\n".join(lines) + "\n"

print(view_settings({}))

