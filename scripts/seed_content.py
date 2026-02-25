#!/usr/bin/env python
"""Seed dummy content for testing."""
import asyncio
import json
import random
from datetime import datetime

SAMPLE_CONTENT = [
    {
        "title": "Introduction to Cross-Platform Publishing",
        "content": "Learn how to automate your content publishing across multiple platforms...",
        "tags": ["automation", "publishing", "tutorial"]
    },
    {
        "title": "Building Scalable Content Systems",
        "content": "Discover best practices for building scalable content distribution systems...",
        "tags": ["scalability", "architecture", "best-practices"]
    },
    {
        "title": "The Future of Content Automation",
        "content": "Explore emerging trends in content automation and AI-powered publishing...",
        "tags": ["future", "ai", "trends"]
    }
]

async def seed_database():
    """Seed the database with sample content."""
    print("Seeding database with sample content...")
    
    for item in SAMPLE_CONTENT:
        # Add metadata
        item["id"] = f"content_{random.randint(1000, 9999)}"
        item["created_at"] = datetime.now().isoformat()
        item["status"] = "draft"
        
        print(f"Created: {item['title']} ({item['id']})")
        
    print(f"Seeded {len(SAMPLE_CONTENT)} content items")

if __name__ == "__main__":
    asyncio.run(seed_database())
