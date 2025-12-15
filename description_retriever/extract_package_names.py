#!/usr/bin/env python3
"""
Script to extract package names from APK files in target_apps directory.
"""

import sys
import os
import re
import subprocess
import tempfile
import shutil
from pathlib import Path


def extract_package_name_from_apk(apk_path: str) -> str:
    """
    Extract package name from an APK file using apktool.
    
    Args:
        apk_path: Path to the APK file
        
    Returns:
        Package name string, or None if extraction fails
    """
    if not os.path.exists(apk_path):
        print(f"Error: APK file not found: {apk_path}")
        return None
    
    # Check if apktool is available
    apktool_path = shutil.which('apktool')
    if not apktool_path:
        print("Error: apktool not found. Please install apktool.")
        return None
    
    temp_dir = None
    try:
        # Create temporary directory for apktool output
        temp_dir = tempfile.mkdtemp(prefix='apk_extract_')
        
        # Run apktool to decode APK
        cmd = [apktool_path, 'd', '-f', '-o', temp_dir, apk_path]
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode != 0:
            return None
        
        # Read AndroidManifest.xml
        manifest_path = os.path.join(temp_dir, 'AndroidManifest.xml')
        if not os.path.exists(manifest_path):
            return None
        
        with open(manifest_path, 'r', encoding='utf-8', errors='ignore') as f:
            manifest_content = f.read()
        
        # Extract package name from manifest
        match = re.search(r'package=["\']([^"\']+)["\']', manifest_content)
        if match:
            return match.group(1)
        else:
            return None
            
    except subprocess.TimeoutExpired:
        return None
    except Exception as e:
        return None
    finally:
        # Clean up temporary directory
        if temp_dir and os.path.exists(temp_dir):
            try:
                shutil.rmtree(temp_dir)
            except:
                pass


def main():
    """Extract package names from all APK files."""
    # Path to target_apps directory (go up one level from description_retriever folder)
    target_apps_dir = os.path.join(os.path.dirname(__file__), '..', 'droidAgentGemini', 'target_apps')
    target_apps_dir = os.path.abspath(target_apps_dir)  # Make absolute path
    
    if not os.path.exists(target_apps_dir):
        print(f"Error: Directory not found: {target_apps_dir}")
        return
    
    # Find all APK files
    apk_files = [f for f in os.listdir(target_apps_dir) if f.endswith('.apk')]
    
    if not apk_files:
        print(f"No APK files found in {target_apps_dir}")
        return
    
    print("="*60)
    print("EXTRACTING PACKAGE NAMES FROM APK FILES")
    print("="*60)
    print()
    
    results = []
    for apk_file in sorted(apk_files):
        apk_path = os.path.join(target_apps_dir, apk_file)
        app_name = os.path.splitext(apk_file)[0]
        
        print(f"Processing: {apk_file}...", end=' ')
        package_name = extract_package_name_from_apk(apk_path)
        
        if package_name:
            print(f"✅ {package_name}")
            results.append((app_name, package_name))
        else:
            print("❌ Failed to extract")
            results.append((app_name, None))
    
    print()
    print("="*60)
    print("SUMMARY")
    print("="*60)
    print()
    
    successful = sum(1 for _, pkg in results if pkg)
    failed = len(results) - successful
    
    print(f"Total APKs: {len(results)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print()
    
    print("Package Names:")
    print("-" * 60)
    for app_name, package_name in results:
        if package_name:
            print(f"{app_name:20s} -> {package_name}")
        else:
            print(f"{app_name:20s} -> (not found)")
    
    print()
    print("="*60)
    print("Python dictionary format:")
    print("="*60)
    print()
    print("package_names = {")
    for app_name, package_name in results:
        if package_name:
            print(f"    '{app_name}': '{package_name}',")
    print("}")


if __name__ == "__main__":
    main()

