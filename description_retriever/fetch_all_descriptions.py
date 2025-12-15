#!/usr/bin/env python3
"""
Script to fetch all app descriptions from Google Play Store and write them to a text file.
"""

import sys
import os
from datetime import datetime

# Add droidagent to path (go up one level from description_retriever folder)
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'droidAgentGemini'))

from droidagent.profiler import get_app_description
from droidagent.utils.apk_utils import get_package_name_for_app
from droidagent.utils.app_store_fetcher import get_playstore_description


def fetch_all_descriptions():
    """Fetch descriptions for all apps and write to file."""
    # Path to target_apps directory (go up one level from description_retriever folder)
    target_apps_dir = os.path.join(os.path.dirname(__file__), '..', 'droidAgentGemini', 'target_apps')
    target_apps_dir = os.path.abspath(target_apps_dir)  # Make absolute path
    
    if not os.path.exists(target_apps_dir):
        print(f"Error: Directory not found: {target_apps_dir}")
        return
    
    # Find all APK files
    apk_files = [f for f in os.listdir(target_apps_dir) if f.endswith('.apk')]
    apk_files = sorted(set(apk_files))  # Remove duplicates and sort
    
    if not apk_files:
        print(f"No APK files found in {target_apps_dir}")
        return
    
    # Extract app names (remove .apk extension)
    app_names = [os.path.splitext(f)[0] for f in apk_files]
    
    print(f"Found {len(app_names)} apps to process...")
    print()
    
    # Output file (save in the same directory as the script)
    output_file = os.path.join(os.path.dirname(__file__), "app_descs.txt")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        # Write header
        f.write("="*80 + "\n")
        f.write("APP DESCRIPTIONS - FETCHED FROM GOOGLE PLAY STORE\n")
        f.write("="*80 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total apps: {len(app_names)}\n")
        f.write("="*80 + "\n\n")
        
        found_count = 0
        not_found_count = 0
        
        for i, app_name in enumerate(app_names, 1):
            print(f"[{i}/{len(app_names)}] Processing: {app_name}...", end=' ')
            
            # Write app header
            f.write("\n" + "="*80 + "\n")
            f.write(f"APP: {app_name}\n")
            f.write("="*80 + "\n\n")
            
            # Try to extract package name
            package_name = get_package_name_for_app(app_name)
            if package_name:
                f.write(f"Package Name: {package_name}\n")
                f.write(f"APK File: {app_name}.apk\n")
                f.write(f"Play Store URL: https://play.google.com/store/apps/details?id={package_name}\n\n")
            else:
                f.write(f"Package Name: (not extracted)\n")
                f.write(f"APK File: {app_name}.apk\n\n")
            
            # Try to fetch description from Play Store
            playstore_description = None
            if package_name:
                playstore_description = get_playstore_description(package_name)
            
            # Also try the integrated function for comparison
            integrated_description = get_app_description(app_name)
            
            # Write results
            if playstore_description:
                found_count += 1
                print("✅ Found on Play Store")
                f.write("Status: ✅ FOUND ON GOOGLE PLAY STORE\n")
                f.write("-"*80 + "\n")
                f.write("Play Store Description:\n")
                f.write("-"*80 + "\n")
                f.write(playstore_description + "\n")
                f.write("\n")
            else:
                not_found_count += 1
                print("❌ Not found on Play Store")
                f.write("Status: ❌ NOT FOUND ON GOOGLE PLAY STORE\n")
                f.write("-"*80 + "\n")
                f.write("No description found for this package name on Play Store.\n")
                f.write("\n")
            
            # Write what get_app_description returned (for comparison)
            f.write("Description Used (from get_app_description):\n")
            f.write("-"*80 + "\n")
            if integrated_description.startswith('A mobile application called'):
                f.write("(Generic fallback description)\n")
            f.write(integrated_description + "\n")
            f.write("\n")
            
            # Write separator
            f.write("\n")
        
        # Write summary
        f.write("\n" + "="*80 + "\n")
        f.write("SUMMARY\n")
        f.write("="*80 + "\n")
        f.write(f"Total apps processed: {len(app_names)}\n")
        f.write(f"Found on Play Store: {found_count}\n")
        f.write(f"Not found on Play Store: {not_found_count}\n")
        f.write("="*80 + "\n")
    
    print()
    print("="*80)
    print("COMPLETE")
    print("="*80)
    print(f"Results written to: {output_file}")
    print(f"Found on Play Store: {found_count}/{len(app_names)}")
    print(f"Not found on Play Store: {not_found_count}/{len(app_names)}")
    print()


if __name__ == "__main__":
    try:
        fetch_all_descriptions()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

