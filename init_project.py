#!/usr/bin/env python3
"""
Project initialization script.
Creates a new FastAPI project from this template.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional


def validate_project_name(name: str) -> bool:
    """Validate project name."""
    pattern = r'^[a-zA-Z][a-zA-Z0-9_-]*$'
    return bool(re.match(pattern, name))


def replace_in_file(file_path: Path, replacements: Dict[str, str]) -> None:
    """Replace placeholders in a file."""
    content = file_path.read_text()
    for old, new in replacements.items():
        content = content.replace(old, new)
    file_path.write_text(content)


def copy_template(template_dir: Path, target_dir: Path, project_name: str) -> None:
    """Copy template files to target directory."""
    # Create target directory
    target_dir.mkdir(parents=True, exist_ok=True)
    
    # Files and directories to skip
    skip_items = {
        '__pycache__',
        '.git',
        'uv.lock',
        'init_project.py',
        '.env',
        'logs',
        '*.pyc',
        '*.pyo',
        '*.db',
    }
    
    # Copy all files and directories
    for item in template_dir.iterdir():
        if any(item.match(pattern) for pattern in skip_items):
            continue
            
        if item.is_dir():
            shutil.copytree(
                item,
                target_dir / item.name,
                ignore=shutil.ignore_patterns(*skip_items)
            )
        else:
            shutil.copy2(item, target_dir / item.name)
    
    # Replacements
    replacements = {
        'py-fast-web-frame': project_name,
        'FastAPI Template': project_name.replace('-', ' ').title(),
    }
    
    # Update project files
    files_to_update = [
        'pyproject.toml',
        'README.md',
        '.env.example',
        'src/app/core/config.py',
    ]
    
    for file_path in files_to_update:
        full_path = target_dir / file_path
        if full_path.exists():
            replace_in_file(full_path, replacements)


def init_git(project_dir: Path) -> None:
    """Initialize git repository."""
    subprocess.run(['git', 'init'], cwd=project_dir, check=True)
    subprocess.run(['git', 'add', '.'], cwd=project_dir, check=True)
    subprocess.run(
        ['git', 'commit', '-m', 'Initial commit from FastAPI template'],
        cwd=project_dir,
        check=True
    )


def setup_environment(project_dir: Path) -> None:
    """Set up development environment."""
    # Copy .env.example to .env
    env_example = project_dir / '.env.example'
    env_file = project_dir / '.env'
    if env_example.exists() and not env_file.exists():
        shutil.copy2(env_example, env_file)
        print("✓ Created .env file from .env.example")
        
        # Generate a secure secret key
        import secrets
        secret_key = secrets.token_urlsafe(32)
        
        # Update secret key in .env
        content = env_file.read_text()
        content = content.replace('your-secret-key-here-change-in-production', secret_key)
        env_file.write_text(content)
        print("✓ Generated secure SECRET_KEY")


def main():
    parser = argparse.ArgumentParser(
        description='Initialize a new FastAPI project from template'
    )
    parser.add_argument(
        'project_name',
        help='Name of the new project (e.g., my-awesome-api)'
    )
    parser.add_argument(
        '--target-dir',
        help='Target directory (default: current directory)',
        default='.'
    )
    parser.add_argument(
        '--no-git',
        action='store_true',
        help='Skip git initialization'
    )
    parser.add_argument(
        '--no-install',
        action='store_true',
        help='Skip dependency installation'
    )
    
    args = parser.parse_args()
    
    # Validate project name
    if not validate_project_name(args.project_name):
        print(f"Error: Invalid project name '{args.project_name}'")
        print("Project name must start with a letter and contain only letters, numbers, hyphens, and underscores")
        sys.exit(1)
    
    # Set up paths
    template_dir = Path(__file__).parent
    target_dir = Path(args.target_dir) / args.project_name
    
    # Check if target already exists
    if target_dir.exists():
        print(f"Error: Directory '{target_dir}' already exists")
        sys.exit(1)
    
    print(f"Creating new FastAPI project: {args.project_name}")
    
    try:
        # Copy template
        print("→ Copying template files...")
        copy_template(template_dir, target_dir, args.project_name)
        print("✓ Template files copied")
        
        # Set up environment
        print("→ Setting up environment...")
        setup_environment(target_dir)
        
        # Initialize git
        if not args.no_git:
            print("→ Initializing git repository...")
            init_git(target_dir)
            print("✓ Git repository initialized")
        
        # Install dependencies
        if not args.no_install:
            print("→ Installing dependencies...")
            # Check if uv is available
            if shutil.which('uv'):
                subprocess.run(['uv', 'sync'], cwd=target_dir, check=True)
                print("✓ Dependencies installed with uv")
            else:
                print("! uv not found, skipping dependency installation")
                print("  Install uv and run 'uv sync' in the project directory")
        
        print(f"\n✨ Project '{args.project_name}' created successfully!")
        print(f"\nNext steps:")
        print(f"  cd {target_dir}")
        if args.no_install or not shutil.which('uv'):
            print(f"  uv sync  # Install dependencies")
        print(f"  ./start.sh  # Start development server")
        print(f"\nProject structure:")
        print(f"  - API endpoints: src/app/api/")
        print(f"  - Core utilities: src/app/core/")
        print(f"  - Database models: src/app/models/")
        print(f"  - Business logic: src/app/services/")
        print(f"  - Tests: tests/")
        
    except Exception as e:
        print(f"\nError: {e}")
        # Clean up on failure
        if target_dir.exists():
            shutil.rmtree(target_dir)
        sys.exit(1)


if __name__ == '__main__':
    main()