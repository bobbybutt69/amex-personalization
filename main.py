import setup
import matcher
import dashboard

print("\n" + "="*60)
print("AMEX MEMBERSHIP VALUE HUB")
print("="*60 + "\n")

print("Step 1: Setting up database...")
setup.setup()

print("Step 2: Analyzing spending patterns...")
matcher.match_offers()

print("Step 3: Creating personalized dashboard...")
dashboard.make_dashboard()

print("Done! Your dashboard is ready.\n")