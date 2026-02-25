#!/bin/bash
# Local environment setup script

echo "Setting up Omni-Publish Automation environment..."

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install poetry
poetry install

# Copy environment variables
cp .env.example .env

# Setup git hooks
poetry run pre-commit install

# Create local directories
mkdir -p data/uploads
mkdir -p logs

echo "Environment setup complete!"
echo "Run 'source venv/bin/activate' to activate the environment"
