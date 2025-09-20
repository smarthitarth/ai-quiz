#!/usr/bin/env python3
"""
Test runner script for AI Quiz Platform MVP Backend
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*60}")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.stdout:
        print("STDOUT:")
        print(result.stdout)
    
    if result.stderr:
        print("STDERR:")
        print(result.stderr)
    
    if result.returncode != 0:
        print(f"❌ {description} failed with exit code {result.returncode}")
        return False
    else:
        print(f"✅ {description} completed successfully")
        return True


def main():
    """Main test runner"""
    print("🧪 AI Quiz Platform MVP Backend - Test Suite")
    print("=" * 60)
    
    # Change to backend directory
    backend_dir = Path(__file__).parent
    os.chdir(backend_dir)
    
    # Install test dependencies
    print("\n📦 Installing test dependencies...")
    install_success = run_command(
        "pip install -r requirements-test.txt",
        "Install test dependencies"
    )
    
    if not install_success:
        print("❌ Failed to install test dependencies")
        sys.exit(1)
    
    # Run linting
    print("\n🔍 Running code linting...")
    lint_success = run_command(
        "python -m flake8 app tests --max-line-length=100 --ignore=E501,W503",
        "Code linting"
    )
    
    # Run type checking
    print("\n🔍 Running type checking...")
    type_success = run_command(
        "python -m mypy app --ignore-missing-imports",
        "Type checking"
    )
    
    # Run unit tests
    print("\n🧪 Running unit tests...")
    unit_success = run_command(
        "python -m pytest tests/ -v --tb=short -m 'not integration'",
        "Unit tests"
    )
    
    # Run integration tests
    print("\n🧪 Running integration tests...")
    integration_success = run_command(
        "python -m pytest tests/ -v --tb=short -m 'integration'",
        "Integration tests"
    )
    
    # Run all tests with coverage
    print("\n📊 Running tests with coverage...")
    coverage_success = run_command(
        "python -m pytest tests/ -v --cov=app --cov-report=term-missing --cov-report=html",
        "Tests with coverage"
    )
    
    # Generate test report
    print("\n📋 Generating test report...")
    report_success = run_command(
        "python -m pytest tests/ --junitxml=test-results.xml --html=test-report.html --self-contained-html",
        "Test report generation"
    )
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    results = [
        ("Install Dependencies", install_success),
        ("Code Linting", lint_success),
        ("Type Checking", type_success),
        ("Unit Tests", unit_success),
        ("Integration Tests", integration_success),
        ("Coverage Report", coverage_success),
        ("Test Report", report_success)
    ]
    
    all_passed = True
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{test_name:<25} {status}")
        if not success:
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 ALL TESTS PASSED!")
        print("The MVP backend is ready for production!")
    else:
        print("⚠️  SOME TESTS FAILED!")
        print("Please fix the failing tests before proceeding.")
    
    print("="*60)
    
    # Exit with appropriate code
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main() 