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
    
    def create_dummy_change(self, date_str):
        """Create a small dummy change for the commit"""
        log_dir = os.path.join(self.repo_path, "daily_logs")
        os.makedirs(log_dir, exist_ok=True)
        
        log_file = os.path.join(log_dir, "activity.log")
        with open(log_file, "a") as f:
            f.write(f"Daily activity logged on {date_str}\n")
    
    def make_commit(self, date, commit_message):
        """Make a commit with the specified date"""
        date_str = date.strftime("%Y-%m-%d")
        time_str = self.get_consistent_random_time(date_str)
        full_datetime = f"{date_str} {time_str}"
        
        try:
            # Create a small change
            self.create_dummy_change(date_str)
            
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