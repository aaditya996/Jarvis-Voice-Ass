import os
import shutil
import glob
from typing import Optional

def create_folder(path: str, folder_name: str) -> str:
    """
    Create a folder named `folder_name` inside `path`.
    """
    try:
        folder_path = os.path.join(path, folder_name)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            return f"Folder '{folder_name}' successfully created at {path}"
        else:
            return f"Folder '{folder_name}' already exists at {path}"
    except Exception as e:
        return f"Error creating folder: {str(e)}"


def delete_folder(path: str, folder_name: str) -> str:
    """
    Delete a folder (and its contents) named `folder_name` inside `path`.
    """
    try:
        folder_path = os.path.join(path, folder_name)
        if os.path.exists(folder_path):
            shutil.rmtree(folder_path)
            return f"Folder '{folder_name}' successfully deleted from {path}"
        else:
            return f"Folder '{folder_name}' not found at {path}"
    except Exception as e:
        return f"Error deleting folder: {str(e)}"


def _normalize_ext(ext: str) -> str:
    """Remove leading dots from extension, keep multi-part extensions like 'tar.gz' intact."""
    return ext.lstrip('.') if ext is not None else ''


def create_file(folder_path: str,
                file_name: str,
                extension: Optional[str] = None,
                default_extension: str = "txt",
                create_folder_if_missing: bool = False) -> str:
    """
    Create a file inside folder_path.

    - `file_name` can be 'app' or 'app.py' or 'my.file.name.py'
    - If `extension` is provided, it will be used (without leading dot).
    - If `extension` is None and `file_name` already contains an extension (has a dot),
      that extension will be kept.
    - If neither extension nor dot in filename, default_extension will be used.
    - If folder doesn't exist and create_folder_if_missing=True, folder will be created.
    """
    try:
        folder_path = os.path.abspath(folder_path)

        if not os.path.exists(folder_path):
            if create_folder_if_missing:
                os.makedirs(folder_path)
            else:
                return f"Folder '{folder_path}' not found!"

        # Determine final filename (including extension)
        if extension:
            ext = _normalize_ext(extension)
            base = file_name.rsplit('.', 1)[0] if '.' in file_name else file_name
            final_name = f"{base}.{ext}"
        else:
            if '.' in file_name:
                final_name = file_name  # user already gave extension(s)
            else:
                final_name = f"{file_name}.{default_extension}"

        file_path = os.path.join(folder_path, final_name)

        if os.path.exists(file_path):
            return f"File '{final_name}' already exists in {folder_path}"

        # create an empty file (utf-8)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("")  # blank file

        return f"File '{final_name}' created in {folder_path}"
    except Exception as e:
        return f"Error creating file: {str(e)}"


def delete_file(folder_path: str,
                file_name: str,
                extension: Optional[str] = None,
                default_extension: str = "txt") -> str:
    """
    Delete a file inside folder_path.

    - `file_name` can be 'app' or 'app.py'.
    - If `extension` provided, target is file_name + '.' + extension (or replace existing extension).
    - If extension is None:
        * If a file exactly matching file_name exists (e.g. 'app.py' or 'app'), it will be deleted.
        * Otherwise it will search for 'file_name.*' matches. If exactly one match found, delete it.
        * If multiple matches found, returns a message asking to specify extension.
    """
    try:
        folder_path = os.path.abspath(folder_path)

        if not os.path.exists(folder_path):
            return f"Folder '{folder_path}' not found!"

        # Case: extension explicitly provided
        if extension:
            ext = _normalize_ext(extension)
            base = file_name.rsplit('.', 1)[0] if '.' in file_name else file_name
            target_name = f"{base}.{ext}"
            target_path = os.path.join(folder_path, target_name)
            if os.path.exists(target_path) and os.path.isfile(target_path):
                os.remove(target_path)
                return f"File '{target_name}' deleted from {folder_path}"
            else:
                return f"File '{target_name}' not found in {folder_path}"

        # Case: extension not provided
        direct_path = os.path.join(folder_path, file_name)
        if os.path.exists(direct_path) and os.path.isfile(direct_path):
            os.remove(direct_path)
            return f"File '{file_name}' deleted from {folder_path}"

        # try default extension (file_name + default_extension)
        default_path = os.path.join(folder_path, f"{file_name}.{default_extension}")
        if os.path.exists(default_path) and os.path.isfile(default_path):
            os.remove(default_path)
            return f"File '{file_name}.{default_extension}' deleted from {folder_path}"

        # search for any matches like file_name.*
        pattern = os.path.join(folder_path, f"{file_name}.*")
        matches = glob.glob(pattern)
        if len(matches) == 1:
            # delete the single matched file
            os.remove(matches[0])
            matched_name = os.path.basename(matches[0])
            return f"File '{matched_name}' deleted from {folder_path}"
        elif len(matches) > 1:
            # ambiguous — multiple files found
            found = ", ".join(os.path.basename(p) for p in matches[:10])  # show up to 10 names
            return (f"Multiple files found matching '{file_name}.*' in {folder_path}: {found}. "
                    "Please specify the extension.")
        else:
            return f"File '{file_name}' not found in {folder_path}"
    except Exception as e:
        return f"Error deleting file: {str(e)}"
