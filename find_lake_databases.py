from googlesearch import search
import time
import random

def find_lake_databases(query, num_results=10):
    """
    Search for lake databases without country-specific parameters
    """
    try:
        results = []
        for url in search(
            query,
            num_results=num_results,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            pause=random.uniform(2, 4)  # Random delay between 2-4 seconds
        ):
            results.append(url)
            time.sleep(random.uniform(0.5, 1.5))  # Additional short delay
        return results
    except Exception as e:
        print(f"⚠️ Search failed: {e}")
        time.sleep(5)  # Wait before retrying
        return []

if __name__ == "__main__":
    # Generic query without country reference
    QUERY = "lake OR waterbody database site:.gov OR site:.edu OR site:.org"
    
    print(f"🔍 Searching for lake databases...\n"
          f"Query: '{QUERY}'\n")
    
    results = find_lake_databases(QUERY, num_results=15)
    
    if results:
        print("\n✅ Found these resources:")
        for i, url in enumerate(results, 1):
            print(f"{i:>2}. {url}")
    else:
        print("\n❌ No results found. Try:")
        print("- Using different search terms")
        print("- Waiting a few minutes before retrying")