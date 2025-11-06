"""
Streamlit Text File Editor
A simple app to upload, preview, edit, and save text files.
"""

import streamlit as st
from pathlib import Path
from datetime import datetime
from text_utils import (
    to_upper, to_lower, strip_text, replace_text, 
    count_substring, get_stats, get_preview
)

# Page configuration
st.set_page_config(page_title="Text File Editor", page_icon="📝")

st.title("📝 Text File Editor")
st.write("Upload a .txt file, apply transformations, and optionally save your changes.")

# Initialize session state
if 'file_content' not in st.session_state:
    st.session_state.file_content = None
if 'original_content' not in st.session_state:
    st.session_state.original_content = None
if 'filename' not in st.session_state:
    st.session_state.filename = None

# File upload section
st.header("1. Upload File")
uploaded_file = st.file_uploader("Choose a text file", type=None)

if uploaded_file is not None:
    # Check file extension
    file_extension = Path(uploaded_file.name).suffix
    
    if file_extension != '.txt':
        st.error("⚠️ Only .txt files are supported.")
        st.session_state.file_content = None
        st.session_state.original_content = None
        st.session_state.filename = None
    else:
        # Read the file
        content = uploaded_file.read().decode('utf-8')
        st.session_state.file_content = content
        st.session_state.original_content = content
        st.session_state.filename = uploaded_file.name
        st.success(f"✅ File '{uploaded_file.name}' uploaded successfully!")

# Only show the rest if we have valid content
if st.session_state.file_content is not None:
    
    # Mode selector
    st.header("2. Select Mode")
    mode = st.radio("Choose operation mode:", ["Read", "Append"], horizontal=True)
    
    if mode == "Read":
        st.info("📖 Read mode: You can view and transform text, but saving is disabled.")
    else:
        st.info("✏️ Append mode: You can add text and save changes.")
    
    # Preview section
    st.header("3. Preview")
    
    # Show statistics
    stats = get_stats(st.session_state.file_content)
    col1, col2, col3 = st.columns(3)
    col1.metric("Lines", stats['line_count'])
    col2.metric("Words", stats['word_count'])
    col3.metric("Characters", stats['char_count'])
    
    # Show first 20 lines
    st.subheader("First 20 lines:")
    preview = get_preview(st.session_state.file_content, 20)
    st.text_area("Preview", preview, height=300, disabled=True)
    
    # String operations
    st.header("4. String Operations")
    st.write("Apply transformations to your text:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("UPPERCASE"):
            st.session_state.file_content = to_upper(st.session_state.file_content)
            st.rerun()
    
    with col2:
        if st.button("lowercase"):
            st.session_state.file_content = to_lower(st.session_state.file_content)
            st.rerun()
    
    with col3:
        if st.button("strip"):
            st.session_state.file_content = strip_text(st.session_state.file_content)
            st.rerun()
    
    # Replace operation
    st.subheader("Replace Text")
    with st.form(key="replace_form"):
        col1, col2 = st.columns(2)
        with col1:
            old_text = st.text_input("Text to replace:")
        with col2:
            new_text = st.text_input("Replace with:")
        
        replace_submit = st.form_submit_button("Replace")
        
        if replace_submit:
            if old_text:
                st.session_state.file_content = replace_text(
                    st.session_state.file_content, old_text, new_text
                )
                st.success(f"Replaced '{old_text}' with '{new_text}'")
                st.rerun()
            else:
                st.warning("Please enter text to replace.")
    
    # Count operation
    st.subheader("Count Substring")
    with st.form(key="count_form"):
        count_text = st.text_input("Substring to count:")
        count_submit = st.form_submit_button("Count")
        
        if count_submit:
            if count_text:
                count = count_substring(st.session_state.file_content, count_text)
                st.success(f"Found '{count_text}' {count} time(s)")
            else:
                st.warning("Please enter a substring to count.")
    
    # Save section
    st.header("5. Save")
    
    if mode == "Read":
        st.warning("🔒 Saving is disabled in Read mode.")
    else:
        # Append mode - allow adding text and saving
        extra_text = st.text_area("Extra text to append:", height=100)
        
        if st.button("💾 Save File"):
            # Prepare final content
            final_content = st.session_state.file_content
            
            if extra_text:
                final_content += "\n" + extra_text
            
            # Add timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            final_content += f"\nProcessed on: {timestamp}"
            
            # Create download button
            new_filename = f"edited_{st.session_state.filename}"
            st.download_button(
                label="⬇️ Download Edited File",
                data=final_content,
                file_name=new_filename,
                mime="text/plain"
            )
            st.success(f"File ready for download as '{new_filename}'")
    
    # Reset button
    st.header("6. Reset")
    if st.button("🔄 Reset to Original"):
        st.session_state.file_content = st.session_state.original_content
        st.rerun()

else:
    st.info("👆 Please upload a .txt file to begin.")