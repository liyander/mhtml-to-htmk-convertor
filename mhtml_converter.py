#!/usr/bin/env python3
"""
MHTML to HTML Converter
Extracts the main HTML content from MHTML files and converts them to standard HTML
Supports batch conversion of all MHTML files in a folder
"""

import re
import base64
import quopri
import os
import glob
from urllib.parse import unquote

def decode_quoted_printable(text):
    """Decode quoted-printable encoded text"""
    try:
        # Replace =3D with = and other quoted-printable sequences
        decoded = quopri.decodestring(text.encode('ascii')).decode('utf-8', errors='ignore')
        return decoded
    except:
        return text

def extract_html_from_mhtml(mhtml_content):
    """Extract HTML content from MHTML file"""
    
    # Find the main HTML content section
    html_pattern = r'Content-Type: text/html.*?Content-Location: [^\r\n]*\r?\n\r?\n(.*?)(?=------MultipartBoundary|$)'
    html_match = re.search(html_pattern, mhtml_content, re.DOTALL | re.IGNORECASE)
    
    if html_match:
        html_content = html_match.group(1)
        
        # Decode quoted-printable encoding
        html_content = decode_quoted_printable(html_content)
        
        # Clean up any remaining encoded characters
        html_content = html_content.replace('=\r\n', '').replace('=\n', '')
        
        return html_content
    
    return None

def create_standalone_html(html_content, title="Converted from MHTML"):
    """Create a standalone HTML file with basic styling"""
    
    # Extract title if present
    title_match = re.search(r'<title[^>]*>(.*?)</title>', html_content, re.IGNORECASE)
    if title_match:
        title = title_match.group(1)
    
    # Add HTB Academy styling based on screenshots
    styled_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
            background-color: #1a2332;
            color: #e8eaed;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: #1c2c3c;
            color: #ecf0f1;
            position: relative;
        }}
        .content-area {{
            padding: 20px 30px;
        }}
        /* HTB Academy styling based on screenshots */
        img {{ max-width: 100%; height: auto; }}
        pre {{ 
            background: #2a3a4a; 
            padding: 15px; 
            border-radius: 4px; 
            overflow-x: auto;
            color: #ecf0f1;
            border: 1px solid #3a4a5a;
        }}
        code {{ 
            background: #2a3a4a; 
            padding: 2px 4px; 
            border-radius: 3px; 
            font-family: 'Consolas', 'Monaco', monospace;
            color: #9ACD32;
        }}
        table {{ 
            border-collapse: collapse; 
            width: 100%; 
            margin: 15px 0;
            background: #2a3a4a;
        }}
        table, th, td {{ 
            border: 1px solid #3a4a5a; 
        }}
        th, td {{ 
            padding: 8px; 
            text-align: left;
            color: #ecf0f1;
        }}
        th {{ 
            background-color: #1c2c3c;
            font-weight: bold;
        }}
        h1, h2, h3, h4, h5, h6 {{
            color: #9ACD32;
        }}
        a {{
            color: #9ACD32;
        }}
        a:hover {{
            color: #B8FF4D;
        }}
        .highlight {{
            color: #9ACD32;
            font-weight: bold;
        }}
        .difficulty-medium {{
            background-color: #FFB142;
            color: #000;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: bold;
        }}
        .difficulty-hard {{
            background-color: #FF5252;
            color: #fff;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: bold;
        }}
        .difficulty-fundamental {{
            background-color: #72B01D;
            color: #fff;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 12px;
            font-weight: bold;
        }}
        .progress-bar {{
            height: 8px;
            background-color: #2a3a4a;
            border-radius: 4px;
            margin: 10px 0;
            overflow: hidden;
        }}
        .progress-fill {{
            height: 100%;
            background-color: #9ACD32;
            width: 0%;
        }}
        .btn {{
            background-color: #2a3a4a;
            color: #9ACD32;
            border: 1px solid #9ACD32;
            padding: 8px 16px;
            border-radius: 4px;
            cursor: pointer;
            font-weight: bold;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            text-decoration: none;
        }}
        .btn:hover {{
            background-color: #3a4a5a;
        }}
        .btn-primary {{
            background-color: #9ACD32;
            color: #1a2332;
        }}
        /* HTB Academy header and footer */
        .header {{
            display: flex;
            align-items: center;
            background-color: #1a2332;
            padding: 10px 20px;
            border-bottom: 1px solid #3a4a5a;
            position: sticky;
            top: 0;
            z-index: 100;
        }}
        .nav-container {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            width: 100%;
        }}
        .logo {{
            display: flex;
            align-items: center;
            color: white;
            font-weight: bold;
            text-decoration: none;
            margin-right: 30px;
        }}
        .cube-logo {{
            width: 36px;
            height: 36px;
            margin-right: 10px;
            color: #9ACD32;
            fill: currentColor;
        }}
        .academy-text {{
            font-weight: 300;
            color: #aaa;
            margin-left: 5px;
        }}
        .navbar {{
            display: flex;
            gap: 20px;
            align-items: center;
        }}
        .nav-link {{
            color: white;
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 5px;
        }}
        .nav-item {{
            display: flex;
            align-items: center;
            padding: 5px 10px;
        }}
        .nav-icon {{
            width: 16px;
            height: 16px;
            fill: white;
        }}
        .user-section {{
            display: flex;
            align-items: center;
            gap: 15px;
        }}
        .purchase-button {{
            background-color: #1c2c3c;
            color: #9ACD32;
            border: none;
            border-radius: 4px;
            padding: 8px 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        .avatar {{
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background-color: #2a3a4a;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #9ACD32;
        }}
        .footer {{
            display: flex;
            justify-content: flex-end;
            align-items: center;
            padding: 15px 20px;
            border-top: 1px solid #3a4a5a;
            background-color: #1c2c3c;
        }}
        .powered-by {{
            display: flex;
            align-items: center;
            font-size: 14px;
            color: #aaa;
        }}
        .powered-by svg {{
            width: 16px;
            height: 16px;
            margin-left: 8px;
            fill: #9ACD32;
        }}
        .module-title {{
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 20px;
        }}
        .breadcrumbs {{
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 20px;
            color: #aaa;
        }}
        .breadcrumbs a {{
            color: #aaa;
            text-decoration: none;
        }}
        .page-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 1px solid #3a4a5a;
        }}
    </style>
</head>
<body>
    <!-- HTB Academy Header -->
    <header class="header">
        <div class="nav-container">
            <div style="display: flex; align-items: center;">
                <a href="#" class="logo">
                    <svg class="cube-logo" viewBox="0 0 24 24">
                        <path d="M12 0L1 6v12l11 6 11-6V6L12 0zm0 2.6L20.9 6 12 9.4 3.1 6 12 2.6zM2.2 7.6L11 11v10.3l-8.8-4.8V7.6zm18.6 0v8.9l-8.8 4.8V11l8.8-3.4z"/>
                    </svg>
                    <span>HTB</span><span class="academy-text">ACADEMY</span>
                </a>
                <div class="navbar">
                    <a href="#" class="nav-link">
                        <svg class="nav-icon" viewBox="0 0 24 24">
                            <path d="M3 13h8V3H3v10zm0 8h8v-6H3v6zm10 0h8V11h-8v10zm0-18v6h8V3h-8z"/>
                        </svg>
                        Dashboard
                    </a>
                    <a href="#" class="nav-link">
                        <svg class="nav-icon" viewBox="0 0 24 24">
                            <path d="M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm-1 9h-4v4h-2v-4H9V9h4V5h2v4h4v2z"/>
                        </svg>
                        Modules
                    </a>
                    <a href="#" class="nav-link">
                        <svg class="nav-icon" viewBox="0 0 24 24">
                            <path d="M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z"/>
                        </svg>
                        Paths
                    </a>
                </div>
            </div>
            <div class="user-section">
                <button class="purchase-button">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="#9ACD32">
                        <path d="M12 0L1 6v12l11 6 11-6V6L12 0zm0 2.6L20.9 6 12 9.4 3.1 6 12 2.6zM2.2 7.6L11 11v10.3l-8.8-4.8V7.6zm18.6 0v8.9l-8.8 4.8V11l8.8-3.4z"/>
                    </svg>
                    Purchase Cubes
                </button>
                <div class="avatar">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                        <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 3c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3zm0 14.2c-2.5 0-4.71-1.28-6-3.22.03-1.99 4-3.08 6-3.08 1.99 0 5.97 1.09 6 3.08-1.29 1.94-3.5 3.22-6 3.22z"/>
                    </svg>
                </div>
            </div>
        </div>
    </header>

    <div class="container">
        <div class="content-area">
            <div class="page-header">
                <div class="module-title">{title}</div>
                <div class="breadcrumbs">
                    <a href="#">Pages</a> / <span>{title}</span>
                </div>
            </div>
            
            <!-- Main content -->
            {html_content}

            <!-- Progress section -->
            <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid #3a4a5a;">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <button class="btn">Next</button>
                    <div>+10 Streak pts</div>
                    <button class="btn btn-primary">
                        <svg style="width: 16px; height: 16px; margin-right: 8px;" viewBox="0 0 24 24" fill="currentColor">
                            <path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41L9 16.17z"/>
                        </svg>
                        Mark Complete & Next
                    </button>
                </div>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <div class="footer">
        <div class="powered-by">
            Powered by
            <svg viewBox="0 0 24 24">
                <path d="M12 0L1 6v12l11 6 11-6V6L12 0zm0 2.6L20.9 6 12 9.4 3.1 6 12 2.6zM2.2 7.6L11 11v10.3l-8.8-4.8V7.6zm18.6 0v8.9l-8.8 4.8V11l8.8-3.4z"/>
            </svg>
            <span style="color: white; margin-left: 5px;">HACKTHEBOX</span>
        </div>
    </div>
</body>
</html>"""
    
    return styled_html

def convert_mhtml_file(input_file, output_file=None):
    """Convert MHTML file to standard HTML"""
    
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        return False
    
    # Read MHTML file
    try:
        with open(input_file, 'r', encoding='utf-8', errors='ignore') as f:
            mhtml_content = f.read()
    except Exception as e:
        print(f"Error reading file '{input_file}': {e}")
        return False
    
    # Extract HTML content
    html_content = extract_html_from_mhtml(mhtml_content)
    
    if not html_content:
        print(f"Error: Could not extract HTML content from '{input_file}'.")
        return False
    
    # Create output filename if not provided
    if not output_file:
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}_converted.html"
    
    # Create standalone HTML
    standalone_html = create_standalone_html(html_content)
    
    # Write output file
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(standalone_html)
        
        print(f"✓ Successfully converted: {os.path.basename(input_file)} → {os.path.basename(output_file)}")
        return True
        
    except Exception as e:
        print(f"Error writing output file '{output_file}': {e}")
        return False

def convert_folder(folder_path, output_folder=None, recursive=False):
    """Convert all MHTML files in a folder to HTML
    
    Args:
        folder_path: Path to the folder containing MHTML files
        output_folder: Path to save the converted HTML files (default: folder_path/converted_html)
        recursive: If True, process subfolders recursively and maintain directory structure
    """
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' not found.")
        return False
    
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a directory.")
        return False
    
    # Create output folder if not specified
    if not output_folder:
        output_folder = os.path.join(folder_path, "converted_html")
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output directory: {output_folder}")
    
    # Lists to track files and success counts
    all_mhtml_files = []
    total_success_count = 0
    
    # Function to process a single directory
    def process_directory(dir_path, rel_path=""):
        nonlocal all_mhtml_files, total_success_count
        
        # Find all MHTML files in the current directory
        mhtml_patterns = [
            os.path.join(dir_path, "*.mhtml"),
            os.path.join(dir_path, "*.mht"),
            os.path.join(dir_path, "*.html")  # Include .html files that might be MHTML
        ]
        
        mhtml_files = []
        for pattern in mhtml_patterns:
            mhtml_files.extend(glob.glob(pattern))
        
        # Filter to only actual MHTML files by checking content
        actual_mhtml_files = []
        for file_path in mhtml_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    first_lines = f.read(1000)
                    if 'MIME-Version:' in first_lines and 'multipart/related' in first_lines:
                        actual_mhtml_files.append((file_path, rel_path))
            except:
                continue
        
        all_mhtml_files.extend(actual_mhtml_files)
        
        # If recursive, process all subdirectories
        if recursive:
            for item in os.listdir(dir_path):
                item_path = os.path.join(dir_path, item)
                if os.path.isdir(item_path):
                    new_rel_path = os.path.join(rel_path, item) if rel_path else item
                    process_directory(item_path, new_rel_path)
    
    # Start processing from the root folder
    process_directory(folder_path)
    
    if not all_mhtml_files:
        if recursive:
            print(f"No MHTML files found in '{folder_path}' or its subfolders")
        else:
            print(f"No MHTML files found in '{folder_path}'")
        return False
    
    print(f"Found {len(all_mhtml_files)} MHTML file(s) to convert:")
    for file_path, rel_path in all_mhtml_files:
        if rel_path:
            print(f"  - {os.path.join(rel_path, os.path.basename(file_path))}")
        else:
            print(f"  - {os.path.basename(file_path)}")
    
    print("\nConverting files...")
    print("-" * 50)
    
    # Convert all found MHTML files
    for file_path, rel_path in all_mhtml_files:
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        
        # Create subfolder in output directory if needed
        if rel_path:
            target_folder = os.path.join(output_folder, rel_path)
            if not os.path.exists(target_folder):
                os.makedirs(target_folder)
            output_file = os.path.join(target_folder, f"{base_name}_converted.html")
        else:
            output_file = os.path.join(output_folder, f"{base_name}_converted.html")
        
        if convert_mhtml_file(file_path, output_file):
            total_success_count += 1
    
    print("-" * 50)
    print(f"Conversion complete: {total_success_count}/{len(all_mhtml_files)} files converted successfully")
    print(f"Output directory: {output_folder}")
    
    return total_success_count > 0

def get_user_input():
    """Get input path from user"""
    print("MHTML to HTML Converter")
    print("=" * 50)
    print("This tool can convert:")
    print("1. A single MHTML file")
    print("2. All MHTML files in a folder")
    print("3. All MHTML files in a folder and its subfolders (recursive)")
    print()
    
    mode = input("Choose conversion mode (1-3): ").strip()
    if mode not in ["1", "2", "3"]:
        print("Invalid choice. Please enter 1, 2, or 3.")
        return None, None
    
    input_path = input("Enter file or folder path: ").strip().strip('"\'')
    
    if not input_path:
        print("No path provided.")
        return None, None
    
    # Convert relative path to absolute
    if not os.path.isabs(input_path):
        input_path = os.path.abspath(input_path)
    
    return input_path, mode

if __name__ == "__main__":
    input_path, mode = get_user_input()
    
    if not input_path:
        exit(1)
    
    if not os.path.exists(input_path):
        print(f"Error: Path '{input_path}' does not exist.")
        exit(1)
    
    if mode == "1" or os.path.isfile(input_path):
        # Single file conversion
        print(f"\nConverting single file: {os.path.basename(input_path)}")
        print("-" * 50)
        
        # Check if it's actually an MHTML file
        try:
            with open(input_path, 'r', encoding='utf-8', errors='ignore') as f:
                first_lines = f.read(1000)
                if 'MIME-Version:' not in first_lines or 'multipart/related' not in first_lines:
                    print("Warning: This doesn't appear to be an MHTML file.")
                    proceed = input("Do you want to continue anyway? (y/n): ").lower().strip()
                    if proceed != 'y':
                        print("Conversion cancelled.")
                        exit(0)
        except:
            pass
        
        base_name = os.path.splitext(input_path)[0]
        output_file = f"{base_name}_converted.html"
        
        if convert_mhtml_file(input_path, output_file):
            print(f"\nYou can now open '{output_file}' in any web browser.")
        else:
            print("\nConversion failed.")
            
    elif mode in ["2", "3"] and os.path.isdir(input_path):
        # Folder conversion (normal or recursive)
        is_recursive = (mode == "3")
        folder_type = "folder and its subfolders" if is_recursive else "folder"
        
        print(f"\nScanning {folder_type}: {input_path}")
        print("-" * 50)
        
        output_folder = input("Enter output folder (press Enter for default): ").strip().strip('"\'')
        if not output_folder:
            output_folder = None
        
        if convert_folder(input_path, output_folder, recursive=is_recursive):
            print(f"\nAll converted files are ready to open in any web browser.")
        else:
            print("\nNo files were converted.")
    else:
        print(f"Error: '{input_path}' is neither a file nor a directory.")
