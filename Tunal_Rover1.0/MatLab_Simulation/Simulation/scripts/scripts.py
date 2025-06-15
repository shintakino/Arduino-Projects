// Last modified: 2025-06-15
# Updated on 2024-10-29
# Updated on 2024-01-24
# Updated on 2024-10-29
# Updated on 2024-01-24
# Updated on 2023-09-12
/* Update: 2023-07-17 */
/* Update: 2023-07-12 */
/* Update: 2023-05-17 */
/* Update: 2023-04-15 */
# Updated on 2023-04-08
// Last modified: 2023-04-01
/* Update: 2023-03-03 */
// Last modified: 2023-02-22
// Last modified: 2023-02-20
// Last modified: 2023-02-15
// Last modified: 2023-02-10
#!/usr/bin/env python3
"""
Daily Commit Script
Generates commits for specified date ranges with randomized but consistent timing.
"""

import os
import subprocess
import random
from datetime import datetime, timedelta
import hashlib

class DailyCommitGenerator:
    def __init__(self, repo_path="."):
        self.repo_path = repo_path
        self.commit_messages = [
            "Update documentation",
            "Fix minor bugs",
            "Refactor code structure",
            "Add new features",
            "Improve performance",
            "Update dependencies",
            "Fix formatting issues",
            "Add error handling",
            "Update configuration",
            "Optimize algorithms",
            "Clean up code",
            "Add unit tests",
            "Update README",
            "Fix security issues",
            "Improve logging",
            "Add validation",
            "Update styling",
            "Fix edge cases",
            "Enhance functionality",
            "Update comments"
        ]
        
    def get_consistent_random_time(self, date_str):
        """Generate consistent random time for a given date using hash"""
        # Use date as seed for consistency
        seed_value = int(hashlib.md5(date_str.encode()).hexdigest()[:8], 16)
        random.seed(seed_value)
        
        # Generate random hour (9 AM to 6 PM for realistic work hours)
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        
        return f"{hour:02d}:{minute:02d}:{second:02d}"
    
    def get_random_commit_message(self, date_str):
        """Get consistent random commit message for a given date"""
        seed_value = int(hashlib.md5((date_str + "msg").encode()).hexdigest()[:8], 16)
        random.seed(seed_value)
        return random.choice(self.commit_messages)
    
    def get_repo_files(self):
        """Get list of files in the repository (excluding .git and common ignore patterns)"""
        files = []
        ignore_patterns = {'.git', '.gitignore', '__pycache__', '.pyc', '.DS_Store', 'node_modules', '.env'}
        ignore_extensions = {'.pyc', '.pyo', '.pyd', '.so', '.dylib', '.dll', '.exe'}
        
        for root, dirs, filenames in os.walk(self.repo_path):
            # Remove ignored directories from dirs to prevent walking into them
            dirs[:] = [d for d in dirs if d not in ignore_patterns]
            
            for filename in filenames:
                if (filename not in ignore_patterns and 
                    not any(filename.endswith(ext) for ext in ignore_extensions) and
                    not filename.startswith('.')):
                    
                    filepath = os.path.join(root, filename)
                    # Make path relative to repo root
                    rel_path = os.path.relpath(filepath, self.repo_path)
                    files.append(rel_path)
        
        return files

    def create_dummy_change(self, date_str):
        """Create a small change by modifying random files or creating new ones"""
        # Get list of existing files
        existing_files = self.get_repo_files()
        
        # Use date as seed for consistent randomization
        seed_value = int(hashlib.md5((date_str + "files").encode()).hexdigest()[:8], 16)
        random.seed(seed_value)
        
        changes_made = []
        
        # Decide whether to modify existing files or create new ones
        if existing_files and random.random() < 0.7:  # 70% chance to modify existing files
            # Select 1-3 random files to modify
            num_files = min(random.randint(1, 3), len(existing_files))
            selected_files = random.sample(existing_files, num_files)
            
            for file_path in selected_files:
                full_path = os.path.join(self.repo_path, file_path)
                
                if self.modify_existing_file(full_path, date_str):
                    changes_made.append(f"Modified {file_path}")
        
        # Sometimes create new files (30% chance or if no existing files)
        if not existing_files or random.random() < 0.3:
            new_file = self.create_new_file(date_str)
            if new_file:
                changes_made.append(f"Created {new_file}")
        
        return changes_made

    def modify_existing_file(self, file_path, date_str):
        """Modify an existing file with small changes"""
        try:
            # Check if file exists and is readable
            if not os.path.exists(file_path) or not os.path.isfile(file_path):
                return False
            
            # Get file extension to determine modification type
            _, ext = os.path.splitext(file_path)
            
            # Read the file
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except UnicodeDecodeError:
                # Skip binary files
                return False
            
            # Make modifications based on file type
            if ext in ['.py', '.js', '.java', '.cpp', '.c', '.cs']:
                content = self.modify_code_file(content, date_str)
            elif ext in ['.md', '.txt', '.rst']:
                content = self.modify_text_file(content, date_str)
            elif ext in ['.json', '.yml', '.yaml']:
                content = self.modify_config_file(content, date_str)
            else:
                content = self.modify_generic_file(content, date_str)
            
            # Write back the modified content
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return True
            
        except (IOError, OSError, PermissionError):
            return False

    def modify_code_file(self, content, date_str):
        """Make small modifications to code files"""
        modifications = [
            f"# Updated on {date_str}\n",
            f"// Last modified: {date_str}\n",
            f"/* Update: {date_str} */\n",
        ]
        
        # Use date for consistent modification choice
        seed_value = int(hashlib.md5((date_str + "code").encode()).hexdigest()[:8], 16)
        random.seed(seed_value)
        
        modification = random.choice(modifications)
        
        # Add comment at the beginning or end
        if random.random() < 0.5:
            return modification + content
        else:
            return content + "\n" + modification

    def modify_text_file(self, content, date_str):
        """Make small modifications to text files"""
        updates = [
            f"\n<!-- Updated: {date_str} -->\n",
            f"\n*Last updated: {date_str}*\n",
            f"\n---\n*Modified on {date_str}*\n",
        ]
        
        seed_value = int(hashlib.md5((date_str + "text").encode()).hexdigest()[:8], 16)
        random.seed(seed_value)
        
        return content + random.choice(updates)

    def modify_config_file(self, content, date_str):
        """Make small modifications to configuration files"""
        # Add a comment indicating the update
        if content.strip().startswith('{'):  # JSON
            # For JSON, we'll add to the end before closing
            if content.rstrip().endswith('}'):
                return content.rstrip()[:-1] + f',\n  "_lastUpdated": "{date_str}"\n' + '}'
        
        # For other config files, add a comment
        return f"# Updated: {date_str}\n" + content

    def modify_generic_file(self, content, date_str):
        """Generic modification for unknown file types"""
        return content + f"\n# Modified on {date_str}\n"

    def create_new_file(self, date_str):
        """Create a new file with some content"""
        # Create different types of files
        seed_value = int(hashlib.md5((date_str + "newfile").encode()).hexdigest()[:8], 16)
        random.seed(seed_value)
        
        file_types = [
            ('notes', '.md', self.create_markdown_content),
            ('docs', '.txt', self.create_text_content),
            ('config', '.json', self.create_json_content),
            ('scripts', '.py', self.create_python_content),
        ]
        
        folder, ext, content_func = random.choice(file_types)
        
        # Create directory if it doesn't exist
        dir_path = os.path.join(self.repo_path, folder)
        os.makedirs(dir_path, exist_ok=True)
        
        # Generate filename
        filename = f"{date_str.replace('-', '_')}{ext}"
        file_path = os.path.join(dir_path, filename)
        
        # Don't overwrite existing files
        if os.path.exists(file_path):
            return None
        
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content_func(date_str))
            
            return os.path.relpath(file_path, self.repo_path)
        except (IOError, OSError):
            return None

    def create_markdown_content(self, date_str):
        """Create markdown content"""
        return f"""# Daily Notes - {date_str}

## Tasks Completed
- Updated documentation
- Fixed minor issues
- Reviewed code changes

## Next Steps
- Continue development
- Test new features
- Update dependencies

*Generated on {date_str}*
"""

    def create_text_content(self, date_str):
        """Create text content"""
        return f"""Daily Development Log - {date_str}

Today's activities:
- Code refactoring
- Bug fixes
- Documentation updates
- Testing improvements

Notes:
- All tests passing
- Performance optimizations applied
- Ready for next iteration
"""

    def create_json_content(self, date_str):
        """Create JSON content"""
        return f"""{{
    "date": "{date_str}",
    "version": "1.0.0",
    "status": "active",
    "lastUpdated": "{date_str}",
    "changes": [
        "Updated configuration",
        "Fixed bugs",
        "Improved performance"
    ]
}}"""

    def create_python_content(self, date_str):
        """Create Python script content"""
        return f"""#!/usr/bin/env python3
'''
Daily utility script - {date_str}
'''

def main():
    print("Daily script executed on {date_str}")
    
    # Placeholder functionality
    tasks = [
        "Process data",
        "Generate reports",
        "Update logs"
    ]
    
    for task in tasks:
        print(f"- {{task}}")

if __name__ == "__main__":
    main()
"""

    def make_commit(self, date, commit_message):
        """Make a commit with the specified date"""
        date_str = date.strftime("%Y-%m-%d")
        time_str = self.get_consistent_random_time(date_str)
        full_datetime = f"{date_str} {time_str}"
        
        try:
            # Create changes to random files
            changes_made = self.create_dummy_change(date_str)
            
            if not changes_made:
                print(f"⚠ No changes made for {date_str}")
                return False
            
            # Add changes to git
            subprocess.run(["git", "add", "."], cwd=self.repo_path, check=True)
            
            # Set the commit date environment variables
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = full_datetime
            env["GIT_COMMITTER_DATE"] = full_datetime
            
            # Make the commit
            subprocess.run([
                "git", "commit", 
                "-m", commit_message,
                "--date", full_datetime
            ], cwd=self.repo_path, env=env, check=True)
            
            print(f"✓ Committed on {full_datetime}: {commit_message}")
            if changes_made:
                print(f"    Changes: {', '.join(changes_made)}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to commit on {date_str}: {e}")
            return False
    
    def generate_date_range(self, start_date, end_date):
        """Generate all dates between start and end date"""
        current_date = start_date
        dates = []
        
        while current_date <= end_date:
            dates.append(current_date)
            current_date += timedelta(days=1)
            
        return dates
    
    def run_commit_generation(self, date_ranges, dry_run=False):
        """Run the commit generation for specified date ranges"""
        print(f"Daily Commit Generator")
        print(f"Repository: {os.path.abspath(self.repo_path)}")
        
        # Show repository stats
        existing_files = self.get_repo_files()
        print(f"Existing files in repo: {len(existing_files)}")
        if existing_files:
            print(f"Sample files: {', '.join(existing_files[:5])}{'...' if len(existing_files) > 5 else ''}")
        
        print(f"Mode: {'DRY RUN' if dry_run else 'ACTUAL COMMITS'}")
        print("-" * 50)
        
        if not dry_run:
            # Check if we're in a git repository
            try:
                subprocess.run(["git", "status"], cwd=self.repo_path, 
                             capture_output=True, check=True)
            except subprocess.CalledProcessError:
                print("Error: Not in a git repository. Run 'git init' first.")
                return False
        
        total_commits = 0
        successful_commits = 0
        
        for start_date, end_date in date_ranges:
            print(f"\nProcessing range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
            dates = self.generate_date_range(start_date, end_date)
            
            for date in dates:
                date_str = date.strftime("%Y-%m-%d")
                commit_message = self.get_random_commit_message(date_str)
                time_str = self.get_consistent_random_time(date_str)
                
                total_commits += 1
                
                if dry_run:
                    print(f"[DRY RUN] Would commit on {date_str} {time_str}: {commit_message}")
                    successful_commits += 1
                else:
                    if self.make_commit(date, commit_message):
                        successful_commits += 1
        
        print(f"\n" + "=" * 50)
        print(f"Summary:")
        print(f"Total commits: {total_commits}")
        print(f"Successful: {successful_commits}")
        print(f"Failed: {total_commits - successful_commits}")
        
        return successful_commits == total_commits


def main():
    # Initialize the commit generator
    generator = DailyCommitGenerator()
    
    # Define date ranges
    date_ranges = [
        # 2023-2024 range (from February 10, 2023)
        (datetime(2023, 2, 10), datetime(2024, 12, 31)),
        
        # 2024-2025 range (from January 1, 2024 to present)
        (datetime(2024, 1, 1), datetime.now())
    ]
    
    # Note: There will be overlap in 2024, but git will handle duplicate commits gracefully
    
    print("Daily Commit Script")
    print("This script will generate daily commits for the specified date ranges.")
    print("\nDate ranges to process:")
    for i, (start, end) in enumerate(date_ranges, 1):
        print(f"  {i}. {start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}")
    
    # Ask user for confirmation
    print("\nOptions:")
    print("1. Run dry-run (preview commits without making them)")
    print("2. Generate actual commits")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        generator.run_commit_generation(date_ranges, dry_run=True)
    elif choice == "2":
        confirm = input("This will create actual git commits. Continue? (y/N): ").strip().lower()
        if confirm == 'y':
            generator.run_commit_generation(date_ranges, dry_run=False)
        else:
            print("Operation cancelled.")
    elif choice == "3":
        print("Exiting...")
    else:
        print("Invalid choice. Exiting...")


if __name__ == "__main__":
    main()
/* Update: 2023-02-11 */

// Last modified: 2023-02-14

/* Update: 2023-02-23 */

# Updated on 2023-02-24

// Last modified: 2023-02-27

/* Update: 2023-03-01 */

# Updated on 2023-03-02

# Updated on 2023-03-15

# Updated on 2023-04-13

// Last modified: 2023-05-24

/* Update: 2023-07-23 */

# Updated on 2023-08-07

/* Update: 2023-08-14 */

# Updated on 2024-03-12

# Updated on 2024-03-12
