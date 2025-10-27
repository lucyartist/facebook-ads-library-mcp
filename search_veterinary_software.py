#!/usr/bin/env python3
"""
Search for Veterinary Software brands in Facebook Ads Library
and analyze their advertising strategies.
"""

from mcp_server import get_meta_platform_id, get_meta_ads
import json

# List of veterinary software brands to search
# Based on market research from German and international markets
veterinary_brands = [
    # German Veterinary Software
    "VetOffice",
    "debevet",
    "Vetera",
    "inbehandlung",
    "VetDream",
    "SoftPac Tierarzt",

    # International Veterinary Software
    "IDEXX Neo",
    "ezyVet",
    "Provet Cloud",
    "Digitail",
    "Covetrus",
    "Avimark",
    "Impromed",
    "Cornerstone",
    "Vetspire",
    "RxWorks",
    "PetDesk",
    "VETtimes",
    "SmartFlow",
    "Vetstoria",
    "PetExec"
]

def search_veterinary_ads():
    """
    Search for veterinary software brands and retrieve their current ads.
    Uses batch processing for efficiency.
    """

    print("=" * 80)
    print("VETERINARY SOFTWARE - FACEBOOK ADS ANALYSIS")
    print("=" * 80)
    print(f"\nSearching for {len(veterinary_brands)} veterinary software brands...\n")

    # Step 1: Get Platform IDs for all brands (batch operation)
    print("STEP 1: Finding brand Platform IDs in Facebook Ads Library...")
    print("-" * 80)

    platform_result = get_meta_platform_id(veterinary_brands)

    if not platform_result.get('success'):
        print(f"❌ Error: {platform_result.get('message')}")
        print(f"Details: {platform_result.get('error')}")
        return

    # Display results
    results = platform_result.get('results', {})
    batch_info = platform_result.get('batch_info', {})

    print(f"✅ Search completed!")
    print(f"   - Brands searched: {batch_info.get('total_requested', 0)}")
    print(f"   - Brands found: {batch_info.get('successful', 0)}")
    print(f"   - Brands not found: {batch_info.get('failed', 0)}")
    print(f"   - Total platform IDs found: {platform_result.get('total_results', 0)}\n")

    # Show which brands were found
    found_brands = []
    platform_ids_to_fetch = []

    print("BRANDS FOUND ON FACEBOOK:")
    print("-" * 80)
    for brand, platforms in results.items():
        if platforms:
            print(f"✓ {brand}")
            found_brands.append(brand)
            # Get first platform ID for each brand
            for platform_name, pid in platforms.items():
                print(f"  └─ {platform_name}: {pid}")
                platform_ids_to_fetch.append(pid)
        else:
            print(f"✗ {brand} - Not found")

    if not found_brands:
        print("\n⚠️  No veterinary software brands found on Facebook.")
        print("This could mean:")
        print("  - They're not currently running Facebook ads")
        print("  - They use different brand names for advertising")
        print("  - The search terms need adjustment")
        return

    # Step 2: Get ads for found brands (batch operation)
    print(f"\n\nSTEP 2: Retrieving current ads for {len(platform_ids_to_fetch)} brands...")
    print("-" * 80)

    ads_result = get_meta_ads(
        platform_ids=platform_ids_to_fetch,
        limit=10,  # Get up to 10 ads per brand
        trim=True  # Keep response manageable
    )

    if not ads_result.get('success'):
        print(f"❌ Error retrieving ads: {ads_result.get('message')}")
        return

    # Analyze the ads
    ads_data = ads_result.get('results', {})
    batch_info = ads_result.get('batch_info', {})

    print(f"✅ Ads retrieved!")
    print(f"   - Total ads found: {ads_result.get('count', 0)}")
    print(f"   - Brands with ads: {batch_info.get('successful', 0)}")
    print(f"   - Brands without ads: {batch_info.get('failed', 0)}\n")

    # Detailed analysis
    print("\nDETAILED AD ANALYSIS:")
    print("=" * 80)

    for platform_id, ads in ads_data.items():
        if not ads:
            continue

        # Find brand name for this platform ID
        brand_name = "Unknown"
        for brand, platforms in results.items():
            for pname, pid in platforms.items():
                if pid == platform_id:
                    brand_name = brand
                    break

        print(f"\n📱 {brand_name.upper()}")
        print(f"   Platform ID: {platform_id}")
        print(f"   Active Ads: {len(ads)}\n")

        # Analyze ad types
        image_ads = sum(1 for ad in ads if 'image' in ad.get('media_type', '').lower())
        video_ads = sum(1 for ad in ads if 'video' in ad.get('media_type', '').lower())

        print(f"   Ad Types:")
        print(f"   └─ Images: {image_ads}")
        print(f"   └─ Videos: {video_ads}")

        # Sample ad messages (first 3)
        print(f"\n   Sample Ad Messages:")
        for i, ad in enumerate(ads[:3], 1):
            body = ad.get('ad_creative_body', 'N/A')[:100]
            print(f"   {i}. {body}...")

        print(f"\n   View all ads: https://www.facebook.com/ads/library/?id={platform_id}")

    # Summary statistics
    print("\n\nMARKET SUMMARY:")
    print("=" * 80)

    total_ads = sum(len(ads) for ads in ads_data.values())
    brands_with_ads = sum(1 for ads in ads_data.values() if ads)

    print(f"Active Brands: {brands_with_ads}/{len(found_brands)}")
    print(f"Total Active Ads: {total_ads}")

    if total_ads > 0:
        avg_ads = total_ads / brands_with_ads if brands_with_ads > 0 else 0
        print(f"Average Ads per Brand: {avg_ads:.1f}")

    print("\n💡 INSIGHTS:")
    print("-" * 80)
    print(f"• {brands_with_ads} veterinary software companies are actively advertising on Facebook")
    print(f"• These brands are running a total of {total_ads} different ad campaigns")
    print("• This indicates a competitive market with active digital marketing")

    # Save results to file
    output_file = "veterinary_software_ads_analysis.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'search_date': str(__import__('datetime').datetime.now()),
            'brands_searched': veterinary_brands,
            'brands_found': found_brands,
            'platform_results': results,
            'ads_data': ads_data,
            'summary': {
                'total_brands_searched': len(veterinary_brands),
                'brands_found': len(found_brands),
                'brands_with_ads': brands_with_ads,
                'total_ads': total_ads
            }
        }, f, indent=2, ensure_ascii=False)

    print(f"\n📄 Full results saved to: {output_file}")
    print("=" * 80)


if __name__ == "__main__":
    try:
        search_veterinary_ads()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\nMake sure you have:")
        print("1. Created a .env file with your SCRAPECREATORS_API_KEY")
        print("2. Get your API key at: https://scrapecreators.com/?via=tntm")
        print("3. Copy .env.template to .env and add your key")
