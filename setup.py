"""
Django CMS Project Setup Script
================================
This script automates the setup process for the Django CMS project.
"""

import os
import sys
import time
import subprocess
import shutil
import platform
from pathlib import Path

# Global variable to store the docker compose command
DOCKER_COMPOSE_CMD = None


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'


def print_header(text):
    """Print a header message"""
    print(f"\n{Colors.BOLD}{Colors.HEADER}{text}{Colors.ENDC}")
    print("=" * len(text))


def print_success(text):
    """Print a success message"""
    print(f"{Colors.OKGREEN}✅ {text}{Colors.ENDC}")


def print_info(text):
    """Print an info message"""
    print(f"{Colors.OKCYAN}ℹ️  {text}{Colors.ENDC}")


def print_error(text):
    """Print an error message"""
    print(f"{Colors.FAIL}❌ {text}{Colors.ENDC}")


def print_warning(text):
    """Print a warning message"""
    print(f"{Colors.WARNING}⚠️  {text}{Colors.ENDC}")


def run_command(command, capture_output=False, check=True):
    """Run a shell command"""
    try:
        if capture_output:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                check=check
            )
            return result.returncode == 0, result.stdout, result.stderr
        else:
            result = subprocess.run(command, shell=True, check=check)
            return result.returncode == 0, None, None
    except subprocess.CalledProcessError as e:
        return False, None, str(e)


def get_docker_compose_command():
    """Detect the appropriate docker compose command based on OS and availability"""
    global DOCKER_COMPOSE_CMD
    
    # On Windows, prefer docker-compose (with hyphen)
    if platform.system() == "Windows":
        # Try docker-compose first on Windows
        success, stdout, _ = run_command("docker-compose --version", capture_output=True, check=False)
        if success:
            DOCKER_COMPOSE_CMD = "docker-compose"
            return DOCKER_COMPOSE_CMD
        # Fallback to docker compose
        success, stdout, _ = run_command("docker compose version", capture_output=True, check=False)
        if success:
            DOCKER_COMPOSE_CMD = "docker compose"
            return DOCKER_COMPOSE_CMD
    else:
        # On Linux/Mac, prefer docker compose (without hyphen, newer version)
        success, stdout, _ = run_command("docker compose version", capture_output=True, check=False)
        if success:
            DOCKER_COMPOSE_CMD = "docker compose"
            return DOCKER_COMPOSE_CMD
        # Fallback to docker-compose
        success, stdout, _ = run_command("docker-compose --version", capture_output=True, check=False)
        if success:
            DOCKER_COMPOSE_CMD = "docker-compose"
            return DOCKER_COMPOSE_CMD
    
    return None


def check_docker():
    """Check if Docker and Docker Compose are installed"""
    print_info("Checking for Docker...")
    
    # Check Docker
    success, stdout, _ = run_command("docker --version", capture_output=True, check=False)
    if not success:
        print_error("Docker is not installed.")
        print_info("Please install Docker from: https://docs.docker.com/get-docker/")
        return False
    print_success(f"Docker is installed: {stdout.strip()}")
    
    # Detect Docker Compose command
    compose_cmd = get_docker_compose_command()
    if not compose_cmd:
        print_error("Docker Compose is not installed.")
        print_info("Please install Docker Compose from: https://docs.docker.com/compose/install/")
        return False
    
    # Get version info
    version_cmd = f"{compose_cmd} version" if compose_cmd == "docker compose" else f"{compose_cmd} --version"
    success, stdout, _ = run_command(version_cmd, capture_output=True, check=False)
    print_success(f"Docker Compose is installed: {stdout.strip()}")
    print_info(f"Using command: {compose_cmd}")
    
    # Check if Docker daemon is running
    success, _, _ = run_command("docker ps", capture_output=True, check=False)
    if not success:
        print_error("Docker daemon is not running.")
        print_info("Please start Docker Desktop or Docker service.")
        return False
    print_success("Docker daemon is running")
    
    return True


def create_env_files():
    """Create environment files from examples"""
    print_info("Setting up environment files...")
    
    # Backend .env
    backend_env = Path("backend/.env")
    backend_env_example = Path("backend/.env.example")
    
    if not backend_env.exists():
        if backend_env_example.exists():
            shutil.copy(backend_env_example, backend_env)
            print_success("Created backend/.env file")
            print_warning("Please edit backend/.env with your settings before deploying to production")
        else:
            print_error("backend/.env.example not found")
            return False
    else:
        print_success("backend/.env file already exists")
    
    # Frontend .env
    frontend_env = Path("frontend/.env")
    frontend_env_example = Path("frontend/.env.example")
    
    if not frontend_env.exists():
        if frontend_env_example.exists():
            shutil.copy(frontend_env_example, frontend_env)
            print_success("Created frontend/.env file")
        else:
            print_error("frontend/.env.example not found")
            return False
    else:
        print_success("frontend/.env file already exists")
    
    return True


def build_containers():
    """Build Docker containers"""
    print_info("Building Docker containers... (this may take a few minutes)")
    success, _, stderr = run_command(f"{DOCKER_COMPOSE_CMD} build", check=False)
    if not success:
        print_error(f"Failed to build containers: {stderr}")
        return False
    print_success("Docker containers built successfully")
    return True


def start_containers():
    """Start Docker containers"""
    print_info("Starting Docker containers...")
    success, _, stderr = run_command(f"{DOCKER_COMPOSE_CMD} up -d", check=False)
    if not success:
        print_error(f"Failed to start containers: {stderr}")
        return False
    print_success("Docker containers started successfully")
    return True


def wait_for_database():
    """Wait for database to be ready"""
    print_info("Waiting for database to be ready...")
    max_attempts = 30
    for attempt in range(max_attempts):
        success, _, _ = run_command(
            f'{DOCKER_COMPOSE_CMD} exec -T db pg_isready -U djangocms_user -d djangocms_db',
            capture_output=True,
            check=False
        )
        if success:
            print_success("Database is ready")
            return True
        time.sleep(1)
        print(f"  Waiting... ({attempt + 1}/{max_attempts})", end='\r')
    
    print_error("\nDatabase failed to start within 30 seconds")
    return False


def run_migrations():
    """Run database migrations"""
    print_info("Running database migrations...")
    success, _, stderr = run_command(
        f"{DOCKER_COMPOSE_CMD} exec -T backend python manage.py migrate",
        check=False
    )
    if not success:
        print_error(f"Failed to run migrations: {stderr}")
        return False
    print_success("Database migrations completed")
    return True


def create_superuser():
    """Create Django superuser"""
    print_info("Creating superuser account...")
    print_warning("Please enter superuser details:")
    
    # Run interactively
    success = os.system(f"{DOCKER_COMPOSE_CMD} exec backend python manage.py createsuperuser")
    
    if success != 0:
        print_warning("Superuser creation skipped or failed")
        print_info("You can create a superuser later with:")
        print_info(f"  {DOCKER_COMPOSE_CMD} exec backend python manage.py createsuperuser")
        return True  # Don't fail the setup
    
    print_success("Superuser created successfully")
    return True


def collect_static():
    """Collect static files"""
    print_info("Collecting static files...")
    success, _, stderr = run_command(
        f"{DOCKER_COMPOSE_CMD} exec -T backend python manage.py collectstatic --noinput",
        check=False
    )
    if not success:
        print_warning(f"Failed to collect static files: {stderr}")
        print_info("You can collect static files later with:")
        print_info(f"  {DOCKER_COMPOSE_CMD} exec backend python manage.py collectstatic")
        return True  # Don't fail the setup
    print_success("Static files collected")
    return True


def print_final_info():
    """Print final information"""
    print_header("✨ Setup Complete!")
    print()
    print(f"{Colors.BOLD}🌐 Access your application:{Colors.ENDC}")
    print(f"   {Colors.OKCYAN}Frontend:{Colors.ENDC}  http://localhost:3000")
    print(f"   {Colors.OKCYAN}Backend:{Colors.ENDC}   http://localhost:8000")
    print(f"   {Colors.OKCYAN}Admin:{Colors.ENDC}     http://localhost:8000/admin")
    print()
    print(f"{Colors.BOLD}📚 Useful commands:{Colors.ENDC}")
    print(f"   {Colors.OKBLUE}View logs:{Colors.ENDC}        {DOCKER_COMPOSE_CMD} logs -f")
    print(f"   {Colors.OKBLUE}Stop containers:{Colors.ENDC}  {DOCKER_COMPOSE_CMD} down")
    print(f"   {Colors.OKBLUE}Restart:{Colors.ENDC}          {DOCKER_COMPOSE_CMD} restart")
    print(f"   {Colors.OKBLUE}Django shell:{Colors.ENDC}     {DOCKER_COMPOSE_CMD} exec backend python manage.py shell")
    print()
    print(f"{Colors.OKGREEN}Happy coding! 🎉{Colors.ENDC}\n")


def cleanup_on_error():
    """Cleanup containers on error"""
    print_warning("Cleaning up...")
    run_command(f"{DOCKER_COMPOSE_CMD} down", check=False)


def main():
    """Main setup function"""
    print_header("🚀 Django CMS Project Setup")
    
    # Change to script directory
    script_dir = Path(__file__).parent.resolve()
    os.chdir(script_dir)
    print_info(f"Working directory: {script_dir}")
    
    try:
        # Step 1: Check Docker
        if not check_docker():
            sys.exit(1)
        
        # Step 2: Create environment files
        if not create_env_files():
            sys.exit(1)
        
        # Step 3: Build containers
        if not build_containers():
            cleanup_on_error()
            sys.exit(1)
        
        # Step 4: Start containers
        if not start_containers():
            cleanup_on_error()
            sys.exit(1)
        
        # Step 5: Wait for database
        if not wait_for_database():
            cleanup_on_error()
            sys.exit(1)
        
        # Step 6: Run migrations
        if not run_migrations():
            cleanup_on_error()
            sys.exit(1)
        
        # Step 7: Create superuser
        create_superuser()  # Don't fail on this
        
        # Step 8: Collect static files
        collect_static()  # Don't fail on this
        
        # Print final info
        print_final_info()
        
    except KeyboardInterrupt:
        print()
        print_warning("\nSetup interrupted by user")
        cleanup_on_error()
        sys.exit(1)
    except Exception as e:
        print_error(f"An unexpected error occurred: {e}")
        cleanup_on_error()
        sys.exit(1)


if __name__ == "__main__":
    main()
