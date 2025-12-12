import os
import sys

def list_files(directory):
    """List all files in the specified directory."""
    try:
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        return files
    except FileNotFoundError:
        print(f"Error: Directory '{directory}' not found.")
        return []


def add_prefix(directory, files, prefix):
    """Add a prefix to all files"""
    for filename in files:
        old_path = os.path.join(directory, new_filename)
        new_filename = prefix + filename
        new_path = os.path.join(directory, new filename)
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")

def add_suffix(directory, files, suffix):
    """Add a suffix before the file extention"""
    for filename in files:
        old_path = os.path.join(directory, filename)
        name, ext = os.path.splitext(filename)
        new_filename = name + suffix + ext
        new_path = os.path.join(directory, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")


