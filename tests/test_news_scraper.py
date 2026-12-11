
from ingestion.news_scraper import extract_article_content


test_articles = [
    {
        "category": "Politics",
        "url": (
            "https://www.dawn.com/news/2050347/"
            "govt-opposition-express-willingness-for-talks-but-"
            "continue-to-trade-blame-in-senate"
        )
    },
    {
        "category": "Technology / Business",
        "url": "https://www.dawn.com/news/2049858"
    },
    {
        "category": "Economy",
        "url": "https://www.dawn.com/news/2050318"
    }
]


successful = 0
failed = 0

for article in test_articles:

    print("\n" + "=" * 70)
    print("Category:", article["category"])
    print("URL:", article["url"])

    result = extract_article_content(article["url"])

    print("Status:", result["status"])
    print("Extracted characters:", result["content_length"])

    if result["status"] == "success":

        content = result["content"]

        print("\nContent preview:")
        print(content[:500])

        # Basic validation
        if len(content.strip()) >= 500:
            print("\nValidation: PASSED")
            successful += 1
        else:
            print("\nValidation: FAILED - Content too short")
            failed += 1

    else:
        print("\nValidation: FAILED")
        print("Error:", result["error"])
        failed += 1


print("\n" + "=" * 70)
print("FINAL TEST SUMMARY")
print("Successful:", successful)
print("Failed:", failed)
print("Total:", len(test_articles))
