import os
import shutil

def organize_logos():
    # Source directory containing all country folders
    source_dir = 'logos'
    # Destination directory for 700x700 logos
    dest_dir = 'all_logos_700x700'
    
    # Create destination directory if it doesn't exist
    os.makedirs(dest_dir, exist_ok=True)
    
    # Walk through all country directories
    for country_dir in os.listdir(source_dir):
        country_path = os.path.join(source_dir, country_dir)
        
        # Skip if not a directory
        if not os.path.isdir(country_path):
            continue
            
        # Path to 700x700 directory for this country
        logos_700_dir = os.path.join(country_path, '700x700')
        
        # If 700x700 directory exists, copy its contents
        if os.path.exists(logos_700_dir):
            for logo_file in os.listdir(logos_700_dir):
                src_file = os.path.join(logos_700_dir, logo_file)
                # Create a unique name by prefixing the country name
                new_name = f"{country_dir}_{logo_file}"
                dest_file = os.path.join(dest_dir, new_name)
                shutil.copy2(src_file, dest_file)
        
        # Remove other size directories
        for size_dir in ['32x32', '64x64', '128x128', '256x256', '512x512']:
            size_path = os.path.join(country_path, size_dir)
            if os.path.exists(size_path):
                shutil.rmtree(size_path)

if __name__ == '__main__':
    organize_logos() 