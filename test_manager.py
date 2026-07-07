from manager.manager_agent import ManagerAgent


manager = ManagerAgent()

report = manager.analyze(

    industry="Healthcare",

    use_case="Medical Diagnosis Assistant",

    top_k=3

)

print()

print("=" * 100)

print("FINAL ENTERPRISE REPORT")

print("=" * 100)

for deployment in report:

    print()

    print("-" * 80)

    print(f"Rank : {deployment['Rank']}")

    print(f"Model : {deployment['Model']}")

    print(f"Hardware : {deployment['Hardware']}")

    print(f"Cost Score : {deployment['Cost Score']}")

    print(f"Trust Score : {deployment['Trust Score']}")

    print(f"Performance Score : {deployment['Performance Score']}")

    print(f"Sustainability Score : {deployment['Sustainability Score']}")

    print(f"RADS Score : {deployment['RADS Score']}")

    print()

    print("Recommendation")

    print()

    print(deployment["Recommendation"])

    print("-" * 80)  