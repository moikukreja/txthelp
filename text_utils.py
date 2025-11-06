"""
Helper functions for text operations.
Each function takes text as input and returns the transformed text.
"""

def to_upper(text):
    """Convert text to uppercase."""
    return text.upper()


def to_lower(text):
    """Convert text to lowercase."""
    return text.lower()


def strip_text(text):
    """Remove leading and trailing whitespace from each line."""
    lines = text.split('\n')
    stripped_lines = [line.strip() for line in lines]
    return '\n'.join(stripped_lines)


def replace_text(text, old, new):
    """Replace all occurrences of 'old' with 'new'."""
    return text.replace(old, new)


def count_substring(text, substring):
    """Count how many times a substring appears in the text."""
    return text.count(substring)


def get_stats(text):
    """
    Calculate basic statistics about the text.
    Returns a dictionary with line_count, word_count, and char_count.
    """
    lines = text.split('\n')
    line_count = len(lines)
    word_count = len(text.split())
    char_count = len(text)
    
    return {
        'line_count': line_count,
        'word_count': word_count,
        'char_count': char_count
    }


def get_preview(text, num_lines=20):
    """Get the first num_lines of text."""
    lines = text.split('\n')
    preview_lines = lines[:num_lines]
    return '\n'.join(preview_lines)