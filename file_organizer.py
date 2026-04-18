import os
import shutil
from pathlib import Path
from datetime import datetime
from gooey import Gooey, GooeyParser

@Gooey(
    program_name="File Organizer by SouthDreams",
    default_size=(700, 600),
    richtext_controls=True
)
def main():
    parser = GooeyParser(description="Organize your files by Type, Date Modified, or File Size")
    
    parser.add_argument(
        'source_folder',
        metavar='Select Folder to Organize',
        widget='DirChooser',
        help='Choose the folder containing files to organize'
    )
    
    parser.add_argument(
        '--organize_by_type',
        action='store_true',
        help='Organize files by file extension (Documents, Images, Videos, etc)'
    )
    
    parser.add_argument(
        '--organize_by_date',
        action='store_true',
        help='Organize files by modification date (Year/Month)'
    )
    
    parser.add_argument(
        '--organize_by_size',
        action='store_true',
        help='Organize files by size (Small < 1MB, Medium 1-10MB, Large > 10MB)'
    )
    
    parser.add_argument(
        '--preview_only',
        action='store_true',
        help='Preview changes without moving files'
    )
    
    args = parser.parse_args()
    
    if not (args.organize_by_type or args.organize_by_date or args.organize_by_size):
        print("❌ Error: Please select at least one organization method!")
        return
    
    source_folder = args.source_folder
    organized_folder = os.path.join(source_folder, 'Organized_Files')
    
    if not args.preview_only:
        os.makedirs(organized_folder, exist_ok=True)
    
    file_count = 0
    
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)
        
        # Skip directories and hidden files
        if os.path.isdir(file_path) or filename.startswith('.'): 
            continue
        
        file_count += 1
        
        # Organize by type
        if args.organize_by_type:
            file_ext = os.path.splitext(filename)[1].lower()
            if not file_ext:
                file_ext = 'No_Extension'
            else:
                file_ext = file_ext.lstrip('.')
            
            type_folder = os.path.join(organized_folder, 'By_Type', file_ext.upper())
            
            if not args.preview_only:
                os.makedirs(type_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(type_folder, filename))
                print(f"✓ Organized by Type: {filename} → {file_ext.upper()}/")
        
        # Organize by date
        if args.organize_by_date:
            mod_time = os.path.getmtime(file_path)
            date = datetime.fromtimestamp(mod_time)
            year_month = date.strftime('%Y/%B')
            
            date_folder = os.path.join(organized_folder, 'By_Date', year_month)
            
            if not args.preview_only:
                os.makedirs(date_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(date_folder, filename))
                print(f"✓ Organized by Date: {filename} → {year_month}/")
        
        # Organize by size
        if args.organize_by_size:
            file_size = os.path.getsize(file_path)
            
            if file_size < 1024 * 1024:
                size_category = 'Small_Under_1MB'
            elif file_size < 1024 * 1024 * 10:
                size_category = 'Medium_1-10MB'
            else:
                size_category = 'Large_Over_10MB'
            
            size_folder = os.path.join(organized_folder, 'By_Size', size_category)
            
            if not args.preview_only:
                os.makedirs(size_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(size_folder, filename))
                print(f"✓ Organized by Size: {filename} → {size_category}/")
    
    if args.preview_only:
        print(f"\n📊 Preview: {file_count} files would be organized")
    else:
        print(f"\n✅ Successfully organized {file_count} files!")
        print(f"📁 Check the 'Organized_Files' folder in your source directory")

if __name__ == '__main__':
    main()
