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
    """Add a prefix to all files."""
    for filename in files:
        old_path = os.path.join(directory, filename)
        new_filename = prefix + filename
        new_path = os.path.join(directory, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")

def add_suffix(directory, files, suffix):
    """Add a suffix before the file extension."""
    for filename in files:
        old_path = os.path.join(directory, filename)
        name, ext = os.path.splitext(filename)
        new_filename = name + suffix + ext
        new_path = os.path.join(directory, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")

def replace_text(directory, files, old_text, new_text):
    """Replace text in filenames."""
    for filename in files:
        if old_text in filename:
            old_path = os.path.join(directory, filename)
            new_filename = filename.replace(old_text, new_text)
            new_path = os.path.join(directory, new_filename)
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_filename}")

def number_files(directory, files, base_name):
    """Rename files with sequential numbering."""
    for i, filename in enumerate(files, start=1):
        old_path = os.path.join(directory, filename)
        ext = os.path.splitext(filename)[1]
        new_filename = f"{base_name}_{i:03d}{ext}"
        new_path = os.path.join(directory, new_filename)
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} -> {new_filename}")

def main():
    print("=== Bulk File Renamer ===\n")
    
    # Get directory path
    directory = input("Enter the directory path (or press Enter for current directory): ").strip()
    if not directory:
        directory = os.getcwd()
    
    # List files
    files = list_files(directory)
    if not files:
        print("No files found in the directory.")
        return
    
    print(f"\nFound {len(files)} files:")
    for i, f in enumerate(files, 1):
        print(f"{i}. {f}")
    
    # Choose operation
    print("\nChoose an operation:")
    print("1. Add prefix")
    print("2. Add suffix")
    print("3. Replace text")
    print("4. Number files sequentially")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ").strip()
    
    if choice == "1":
        prefix = input("Enter prefix to add: ")
        confirm = input(f"This will rename {len(files)} files. Continue? (y/n): ")
        if confirm.lower() == 'y':
            add_prefix(directory, files, prefix)
            print("\nRenaming complete!")
    
    elif choice == "2":
        suffix = input("Enter suffix to add: ")
        confirm = input(f"This will rename {len(files)} files. Continue? (y/n): ")
        if confirm.lower() == 'y':
            add_suffix(directory, files, suffix)
            print("\nRenaming complete!")
    
    elif choice == "3":
        old_text = input("Enter text to replace: ")
        new_text = input("Enter new text: ")
        confirm = input(f"This will rename files containing '{old_text}'. Continue? (y/n): ")
        if confirm.lower() == 'y':
            replace_text(directory, files, old_text, new_text)
            print("\nRenaming complete!")
    
    elif choice == "4":
        base_name = input("Enter base name for files: ")
        confirm = input(f"This will rename {len(files)} files. Continue? (y/n): ")
        if confirm.lower() == 'y':
            number_files(directory, files, base_name)
            print("\nRenaming complete!")
    
    elif choice == "5":
        print("Exiting...")
        return
    
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()