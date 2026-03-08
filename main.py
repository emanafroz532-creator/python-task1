import asyncio
import random
from dotenv import load_dotenv
import os

load_dotenv()  # .env file read

API_KEY_1 = os.getenv("API_KEY_1")
API_KEY_2 = os.getenv("API_KEY_2")
API_KEY_3 = os.getenv("API_KEY_3")

# Simulated async fetch functions
async def fetch_source_1():
    await asyncio.sleep(random.uniform(0.5, 1.5))  # simulate network delay
    return [{"id": 1, "name": "Alice", "score": random.randint(60, 100)}]

async def fetch_source_2():
    await asyncio.sleep(random.uniform(0.5, 1.5))
    return [{"id": 2, "name": "Bob", "score": random.randint(50, 100)}]

async def fetch_source_3():
    await asyncio.sleep(random.uniform(0.5, 1.5))
    return [{"id": 3, "name": "Charlie", "score": random.randint(40, 100)}]

async def main():
    print("📊 Starting async data sync...")

    # Run all sources concurrently
    results = await asyncio.gather(
        fetch_source_1(),
        fetch_source_2(),
        fetch_source_3()
    )

    # Merge results
    merged_data = []
    for data in results:
        merged_data.extend(data)

    # Display summary
    print("\n=== Combined Student Data ===")
    for student in merged_data:
        print(f"ID: {student['id']}, Name: {student['name']}, Score: {student['score']}")

    # Simple statistics
    avg_score = sum(s['score'] for s in merged_data) / len(merged_data)
    print(f"\nAverage Score: {avg_score:.2f}")

if __name__ == "__main__":
    asyncio.run(main())