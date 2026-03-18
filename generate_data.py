import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

NUM_ACCOUNTS = 50

INDUSTRIES = ["Fintech", "HR Tech", "MarTech", "Developer Tools",
              "Legal Tech"]
TIERS = ["Enterprise", "Mid-Market", "SMB"]
CSMS = ["Derrick", "Priya", "Marcus", "Sofia"]

def generate_accounts():
    accounts = []

    for i in range(NUM_ACCOUNTS):
        tier = random.choices(TIERS, weights=[0.2, 0.5, 0.3])[0]

        arr = {
            "Enterprise": round(random.uniform(80000, 300000), -3),
            "Mid-Market": round(random.uniform(20000, 79000), -3),
            "SMB":        round(random.uniform(5000, 19000), -3)
        }[tier]

        days_since_login     = random.randint(0, 60)
        feature_adoption_pct = round(random.uniform(0.1, 1.0), 2)
        support_tickets_open = random.randint(0, 10)
        nps_score            = random.randint(1, 10)
        months_to_renewal    = random.randint(1, 12)
        executive_sponsor    = random.choice([True, False])

        #health score formula
        health = (
            (1 - min(days_since_login / 60, 1)) * 30 + #recency of login
            feature_adoption_pct                   *25 + #product adoption
            (nps_score / 10)                       *25 + #satisfaction
            (1 - min(support_tickets_open / 10, 1)) * 10 + #low open tickets = good
            (1 if executive_sponsor else 0)         * 10 #executive sponsor present
        )

        accounts.append({
            "account_id":           f"ACC-{1000 + i}",
            "company_name":         f"Company {chr(65 + i % 26)}{i}",
            "industry":             random.choice(INDUSTRIES),
            "tier":                 tier,
            "csm_owner":            random.choice(CSMS),
            'arr':                  arr,
            "days_since_login":     days_since_login,
            "feature_adoption_pct": feature_adoption_pct,
            "support_tickets_open": support_tickets_open,
            "nps_score":            nps_score,
            "months_to_renewal":    months_to_renewal,
            "executive_sponsor":    executive_sponsor,
            "health_score":         round(health, 1)
        })

    return pd.DataFrame(accounts)
    
def assign_risk(health_score):
        if health_score >= 70:
            return "Low"
        elif health_score >= 45:
            return "Medium"
        else:
            return "High"


if __name__ == "__main__":
    df = generate_accounts()
    df["churn_risk"] = df["health_score"].apply(assign_risk)
    df.to_csv("customers.csv", index=False)
    print(f"Generated {len(df)} accounts")
    print(df[["company_name", "tier", "arr", "health_score", "churn_risk"]].head(10))


